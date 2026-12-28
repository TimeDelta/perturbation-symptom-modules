#!/bin/bash
# Fetch every raw input that has no fetch script of its own, into data/raw/, and check each against the size and
# SHA-256 that docs/data_sources.md records. Written 10 October 2026, when a new container had to rebuild
# data/processed from nothing and seven of these inputs had a host in the documents but no URL.
#
# Each file is skipped when it already exists with a non-zero size, so the script is resumable. A recorded SHA-256 that
# does not match is reported as DRIFT and the file is kept: several sources are rolling (docs/data_sources.md), so a
# drift is a fact to record against the rebuild, not a reason to stop it. The report goes to
# data/raw/fetch_raw_sources_report.tsv with one row per file: path, bytes, sha256, recorded sha256 or "-", status.
# A FAILED row stops the script with exit status 1; a KEPT row (a re-fetch that failed where an earlier copy is held,
# so far only the ChEMBL rat-behaviour pages) does not. Two more statuses stop it, added on 27 November 2026 after the
# fetch of 23 November brought a Human Protein Atlas release the build cannot read (docs/data_layer_rebuild.md):
# SHORT, a body under SHORTEST_PLAUSIBLE_DOWNLOAD_BYTES whose SHA-256 is not the recorded one (an empty answer or a
# short error message served with a success code), which is moved aside to DESTINATION.short so that no build reads it
# and the next run fetches it again; and UNREADABLE, when experiments/check_hpa_downloads.py, which runs the build's own
# HPA readers, cannot read the HPA files (two until 12 December 2026, three since, with HPA's per-cluster file of decision
# 9.155 (15)). A hash pin does not catch the second, since proteinatlas.org serves the current release at an
# unversioned address. A row with status SUPERSEDED (since 4 December 2026, Human-GEM only) is a
# held file of another release that was moved aside before the pinned one was fetched; it does not stop the script.
#
# Sources with their own script are not fetched here: experiments/fetch_chembl_drug_targets.py,
# fetch_node_descriptor_sources.py (UniProt proteome, GO, hp-base.owl, ChEBI), fetch_reactome_pathways.py,
# fetch_plasma_binder_annotations.py, fetch_organelle_channel_annotations.py (decision 9.75),
# fetch_onsides_identifier_bridge.py, fetch_fraction_unbound_database.py, fetch_pubtator_relations.py,
# fetch_ctd_chemical_disease.py and
# python -m mechanistic_pathway_learning.evidence.gene_identifier_map (HGNC). The one script this file does call is
# experiments/fetch_sfari_mouse_models.py (decision 9.93) and experiments/fetch_chembl_rat_behaviour.py (9.94), because
# neither source has a file to fetch with curl.
#
# Usage: bash scripts/fetch_raw_sources.sh [--with-cellxgene]
#   --with-cellxgene also fetches, from CZ CELLxGENE, the adult human brain atlas files of two cell clusters: the four
#   dissections holding cluster 395 (1.24 GB), which experiments/build_dopaminergic_expression.py reads and which no
#   build step reads since 4 December 2026, when the dopaminergic class became HPA's own type (decision 9.155 (8));
#   and, since 20 November 2026 (commit cb4f6c9), the twelve files holding cluster 400 (the Splatter supercluster file
#   and eleven dissections, 8.39 GB), the first of which graph/siletti_cluster_classes.py reads, since 4 December 2026,
#   for the three forebrain cholinergic classes of amendment item 37b. From 28 November to 4 December 2026 it also had
#   the HPA check ask for the cluster type the dopaminergic class was scaled against.
set -uo pipefail
repository_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repository_root"
raw_directory="data/raw"
report_path="$raw_directory/fetch_raw_sources_report.tsv"
mkdir -p "$raw_directory"
printf 'path\tbytes\tsha256\trecorded_sha256\tstatus\n' > "$report_path"
with_cellxgene="no"
if [ "${1:-}" = "--with-cellxgene" ]; then
  with_cellxgene="yes"
fi

# The Human Phenotype Ontology release docs/data_sources.md pins. The README's commands use releases/latest, which
# moves; the tag does not.
hpo_release="v2026-09-01"
hpo_release_url="https://github.com/obophenotype/human-phenotype-ontology/releases/download/$hpo_release"

# Below this many bytes a download with no matching recorded SHA-256 is reported SHORT. Chosen on 27 November 2026
# against the report of 24 November: the smallest file this script fetches is the ESM-2 contact regression at 1,959
# bytes, which is pinned by its hash and so never SHORT, and the smallest unpinned one is 19,984 bytes (IMPC's
# README). The value is an engineering guard on downloads; nothing in a build reads it.
SHORTEST_PLAUSIBLE_DOWNLOAD_BYTES=1024

fetch() {
  # fetch DESTINATION URL [RECORDED_SHA256] [CA_BUNDLE]
  # CA_BUNDLE replaces curl's default bundle for this one fetch; bundle_with_trust_anchor makes one that keeps the
  # default and adds a single pinned root, which is how the zfin.org downloads below are verified
  local destination_path="$1" source_url="$2" recorded_sha256="${3:--}" ca_bundle="${4:-}" status="fetched"
  local curl_trust=()
  if [ -n "$ca_bundle" ]; then
    curl_trust=(--cacert "$ca_bundle")
  fi
  mkdir -p "$(dirname "$destination_path")"
  if [ -s "$destination_path" ]; then
    status="present"
  elif ! curl --fail --silent --show-error --location --retry 3 --retry-delay 5 "${curl_trust[@]}" --output "$destination_path.partial" "$source_url"; then
    rm -f "$destination_path.partial"
    printf '%s\t0\t-\t%s\tFAILED\n' "$destination_path" "$recorded_sha256" >> "$report_path"
    echo "FAILED $destination_path from $source_url" >&2
    return 1
  else
    mv "$destination_path.partial" "$destination_path"
  fi
  local measured_sha256 measured_bytes
  measured_sha256="$(sha256sum "$destination_path" | cut -d' ' -f1)"
  measured_bytes="$(stat -c %s "$destination_path")"
  if [ "$recorded_sha256" != "-" ] && [ "$recorded_sha256" != "$measured_sha256" ]; then
    status="DRIFT"
  fi
  if [ "$measured_bytes" -lt "$SHORTEST_PLAUSIBLE_DOWNLOAD_BYTES" ] && [ "$recorded_sha256" != "$measured_sha256" ]; then
    status="SHORT"
    mv "$destination_path" "$destination_path.short"
  fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$destination_path" "$measured_bytes" "$measured_sha256" "$recorded_sha256" "$status" >> "$report_path"
  echo "$status $destination_path ($measured_bytes bytes)"
  if [ "$status" = "SHORT" ]; then
    echo "SHORT $destination_path: $measured_bytes bytes, kept aside as $destination_path.short" >&2
    return 1
  fi
}

bundle_with_trust_anchor() {
  # bundle_with_trust_anchor ANCHOR_PEM PINNED_SHA256_FINGERPRINT: print the path of a temporary CA bundle holding the
  # default bundle and the one root ANCHOR_PEM holds, after checking that root's fingerprint against the pin. A root
  # added this way is trusted only by the fetches that are passed the bundle, never by the container's trust store.
  local anchor_path="$1" pinned_fingerprint="$2" measured_fingerprint default_bundle combined_bundle
  if ! command -v openssl >/dev/null; then
    echo "REFUSED $anchor_path: openssl is not installed, so its fingerprint cannot be checked" >&2
    return 1
  fi
  measured_fingerprint="$(openssl x509 -in "$anchor_path" -noout -fingerprint -sha256 | cut -d= -f2)"
  if [ "$measured_fingerprint" != "$pinned_fingerprint" ]; then
    echo "REFUSED $anchor_path: its fingerprint $measured_fingerprint is not the pinned $pinned_fingerprint" >&2
    return 1
  fi
  default_bundle="${CURL_CA_BUNDLE:-${SSL_CERT_FILE:-/etc/ssl/certs/ca-certificates.crt}}"
  combined_bundle="$(mktemp)"
  cat "$default_bundle" "$anchor_path" > "$combined_bundle"
  echo "$combined_bundle"
}

# Human Phenotype Ontology: the ontology, the gene annotations, and the two files the evidence assembler reads when
# present (phenotype.hpoa for frequency and provenance, genes_to_disease.txt for the disease clusters). The assembler
# treats the last two as optional, so a missing one changes grades without an error.
# Pinned by SHA-256 since 28 December 2026 (the owner, asked whether to pin these as the Human-GEM files are:
# "yes"), because the release tag alone did not hold the files still. Re-running
# experiments/audit_hpo_term_expansion.py on 28 December from this same tag gave 81 Human-GEM genes under
# HP:0007018 with 44, 39 and 65 reachable through no other term, where docs/generated/hpo_term_audit.md,
# generated on 27 November 2026 at commit 1577bd4, records 76 with 41, 36 and 61. Both runs read
# "hp/releases/2026-09-01" from inside hp.obo, so the assets served under the tag had changed with no change of
# release, and nothing here would have caught it. These four hashes are the files as served on 28 December 2026;
# the file that produced the 27 November page is not on any machine of this project, so its hash is unknown and
# that page is NOT reproducible from these pins. A mismatch reports DRIFT in the fetch report and keeps the held
# file, which is fetch()'s own behaviour and is the whole point here: it makes a silent change visible. The
# Human-GEM files below go further and move a mismatched file aside, because the corrections table is written
# against their pinned release; no table of this project is written against an HPO release that way.
declare -A hpo_sha256=(
  [hp.obo]=93dace952fcb3ec4728818857f6ba76bc2d5312f4d83266519b8694b8e798f22
  [genes_to_phenotype.txt]=507a17bff9c49e6329fbd88b1f91734fa7e9fdea5c06304044c0892eb6ab248c
  [phenotype.hpoa]=e89aa39c8f97bf5a52c5d160f9250a603681d630ade8ec2679d84ac5aece1f72
  [genes_to_disease.txt]=7937a1b92779dc8614e39ace623b443c7c71dd15e4de11d5e52b14e331ab5978
)
for hpo_file in hp.obo genes_to_phenotype.txt phenotype.hpoa genes_to_disease.txt; do
  fetch "$raw_directory/hpo/$hpo_file" "$hpo_release_url/$hpo_file" "${hpo_sha256[$hpo_file]}"
done

# Human-GEM 2.1.1 by its tag (commit 6812be2a5c15 of 7 October 2026), the latest upstream release on 4 December 2026,
# each file pinned by its SHA-256 (decision 9.151 (1): before the lockbox draw the pin moves to the latest release then
# published, not to the develop branch). Upstream's README says to "download the latest release" and that the model is
# in the model/ directory; these are the model files at the release's tag, and raw.githubusercontent.com served no
# robots file on 4 December 2026, so no exception of CLAUDE.md is needed. configs/human_gem_corrections.csv is written
# against this release (graph/human_gem_corrections.py, PINNED_HUMAN_GEM_RELEASE, holds the same tag and hashes, and
# tests/test_human_gem_identifier_guards.py checks that the two agree). Until 4 December 2026 the pin was the tag v2.0.1
# (commit 93e8d292a0cb) with no hash recorded. Before 10 October 2026 the README fetched the main branch, which moved to
# 2.1.1 on 7 October 2026: a build from main on 10 October gave 12,748 reactions and 8,374 metabolites against the
# 12,877 and 8,460 of data/releases/v0.4/graph_full (v2.0.1), so a branch is not a pin.
# A held file whose SHA-256 is not the pinned one is a file of another release, not drift of this one, so it is moved
# aside to <file>.sha256-<its first 12 digits> and the pinned file fetched in its place; fetch() alone would keep it
# and report DRIFT, and the build would then read the old release under corrections written for this one.
human_gem_tag="v2.1.1"
declare -A human_gem_sha256=(
  [Human-GEM.xml]=dc0efd8009a8b680bde7040440f2e3592027dd118833445092ebd8d7bc425ddf
  [Human-GEM.yml]=daee00ca38930ffbfd2739b6c3be5e58dde4c11dd36b192b0b30ff7ee2c5a904
  [genes.tsv]=3d56ce634b26f7d327702e0bee2b309533e9e4b75435b9d2b063af8238ccf0e4
  [metabolites.tsv]=0b7509a37fe4e92bea3d1cbf2d0e7f87183ecf7bda81173770fa4a1a1ee32a96
  [reactions.tsv]=fc24110e552538a88a0c40fbdcae4be4adc00485824b0d6c8773a08a3420405e
)
for human_gem_file in Human-GEM.xml Human-GEM.yml genes.tsv metabolites.tsv reactions.tsv; do
  human_gem_path="$raw_directory/Human-GEM/model/$human_gem_file"
  if [ -s "$human_gem_path" ]; then
    held_sha256="$(sha256sum "$human_gem_path" | cut -d' ' -f1)"
    if [ "$held_sha256" != "${human_gem_sha256[$human_gem_file]}" ]; then
      superseded_path="$human_gem_path.sha256-${held_sha256:0:12}"
      mv "$human_gem_path" "$superseded_path"
      printf '%s\t%s\t%s\t%s\tSUPERSEDED\n' "$superseded_path" "$(stat -c %s "$superseded_path")" "$held_sha256" "${human_gem_sha256[$human_gem_file]}" >> "$report_path"
      echo "SUPERSEDED $human_gem_path: not the pinned Human-GEM $human_gem_tag, moved aside to $superseded_path"
    fi
  fi
  fetch "$human_gem_path" "https://raw.githubusercontent.com/SysBioChalmers/Human-GEM/$human_gem_tag/model/$human_gem_file" "${human_gem_sha256[$human_gem_file]}"
done

# SIDER 4.1.
for sider_file in meddra_all_se.tsv.gz meddra_freq.tsv.gz meddra_all_indications.tsv.gz drug_names.tsv drug_atc.tsv; do
  fetch "$raw_directory/sider_4.1/$sider_file" "https://sideeffects.embl.de/media/download/$sider_file"
done

# OmniPath web service: signalling, CollecTRI regulons and small-molecule interactions. A live service with no
# release tag, so the row counts of docs/data_sources.md (126,124, 64,515 and 6,553) are the only check.
# On 15 October 2026 the service rejected the field `n_references` ("Unknown values for argument `fields`") with a
# 282-byte error body served as a normal response, so the field is left out; https://omnipathdb.org/queries/interactions
# lists the fields it still accepts. No reader of these files uses the column, and the two downloads without it hold
# the recorded 126,124 and 64,515 rows.
# Pinned by SHA-256 since 28 December 2026 (the owner: "Pin them please"), after the sweep of that day found this
# file under docs/generated/binds_resource_precision.md with no hash of any kind. Unlike a dated release, this is a
# live query and the path IntAct serves below is "current", so BOTH are expected to change when the provider
# updates: a DRIFT line here says the upstream data moved, which is normal, not that a promise was broken as it was
# for the HPO release of 28 December. The hash is still worth holding, because it is what ties a generated page's
# numbers to the bytes they were computed from, which is exactly what the HPO episode showed was missing. A session
# that sees DRIFT regenerates the page that reads the file and records the new hash with it; it does not treat the
# file as corrupt. Measured on 28 December 2026, when the download held 126,124 data rows and a header, matching
# the count recorded in the comment above.
fetch "$raw_directory/omnipath/omnipath_interactions.tsv" "https://omnipathdb.org/interactions?datasets=omnipath,pathwayextra,ligrecextra&genesymbols=1&fields=sources,references,type,curation_effort&organisms=9606&format=tsv" 5bceb171092df08309003fce71e05c15e6eb43d0dcdc6457573a3f45fe441958
fetch "$raw_directory/omnipath/collectri_interactions.tsv" "https://omnipathdb.org/interactions?datasets=collectri&genesymbols=1&fields=sources,references&organisms=9606&format=tsv"
fetch "$raw_directory/omnipath/small_molecule_protein.tsv" "https://omnipathdb.org/interactions?types=small_molecule_protein&genesymbols=1&fields=sources,references,type&organisms=9606&format=tsv"
# The same signalling and regulon datasets with the evidences field (decision 9.70): per interaction, the support for
# its positive sign, its negative sign, its direction and its occurrence apart, and CollecTRI's sign_decision ("PMID",
# "default activation", "regulon"), none of which the TSV downloads above carry. graph/sign_evidence.py reads them for
# the sign columns of the edge evidence table. The first downloads (17 October 2026, 126,125 and 64,516 interactions)
# have their SHA-256 in docs/data_sources.md; the service is live, so a new download is checked by its counts.
fetch "$raw_directory/omnipath/omnipath_interactions_evidences.json" "https://omnipathdb.org/interactions?datasets=omnipath,pathwayextra,ligrecextra&genesymbols=1&fields=evidences&organisms=9606&format=json"
fetch "$raw_directory/omnipath/collectri_interactions_evidences.json" "https://omnipathdb.org/interactions?datasets=collectri&genesymbols=1&fields=evidences&organisms=9606&format=json"

# GTEx v10 median gene TPM (8,846,936 bytes recorded in docs/alternative_sources.md), pinned by its SHA-256 since
# 8 December 2026: the hash of the copy on disk, file date 23 November 2026, which the Fable check of decision 9.166
# (docs/records/2026-12/decision_9166_recount_check_2026-12-08.md) read and found unpinned here.
fetch "$raw_directory/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz" "https://storage.googleapis.com/adult-gtex/bulk-gex/v10/rna-seq/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz" b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294

# Human Protein Atlas: brain regions and single-nucleus cell types. The region file is pinned since 27 November 2026 to
# the release fetched on 23 November (zip member dated 10 November 2026), which the owner ruled is used (decision 9.155:
# "Just use the new one"), and the per-type file as the paragraph below says; until 27 November 2026 the pins were
# 108fb699 and a287c1ab, the release of 7 October.
# The address serves the current release, so the files are then read with the build's own readers (experiments/check_hpa_downloads.py): a release whose cluster types
# CELL_CLASS_OF_CLUSTER_TYPE does not name, that lacks a type decision 9.155 rules on, or whose Purkinje type cannot be
# read back as one cluster's reads is reported UNREADABLE here rather than at the base graph of a rebuild. The 48 types
# of the pinned release have had a class each, or none, since 4 December 2026 (9.155 (6) to (13)); from 27 November to
# 4 December 2026 they had none, so this check failed and stopped every stage of scripts/rebuild_data_layer.sh. From 28
# November to 4 December 2026, under --with-cellxgene, the check also asked for the cluster type
# experiments/build_dopaminergic_expression.py scaled against; that step is no longer part of the build.
# The per-type file is HPA's latest released version, 26.0, since 13 December 2026: row 9.155's addition of 7 December
# 2026 rules that the HPA inputs are those of that version, whose data page lists rna_single_nuclei_cell_type.tsv.zip.
# From 27 November to 13 December 2026 the pin was the unlisted rna_single_nuclei_cluster_type.tsv.zip (b24e46d4...),
# which holds the same 48 types and 19,580 genes; the move waited from 7 to 13 December 2026 because hpa_type_reads
# (graph/siletti_cluster_classes.py) refused 26.0's "cerebellar purkinje cells" type, whose values are the earlier
# file's or 0.1 nCPM below them, until it fitted a shift beside the step. The type column is "Cell type" in 26.0's file
# and "Cluster type" in the earlier one; read_hpa_cell_type_table (graph/brain_expression_descriptors.py) reads either.
hpa_region_table_path="$raw_directory/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip"
hpa_cluster_type_table_path="$raw_directory/hpa/rna_single_nuclei_cell_type/rna_single_nuclei_cell_type.tsv.zip"
fetch "$hpa_region_table_path" "https://www.proteinatlas.org/download/tsv/rna_brain_region_hpa.tsv.zip" a6cd5e1423085c56f673ee4771f5dbca9a0ef4ecb257d7efa3f06b7887b4340d
fetch "$hpa_cluster_type_table_path" "https://www.proteinatlas.org/download/tsv/rna_single_nuclei_cell_type.tsv.zip" e3b09b5d8feab271eb4e82489f6d20d91ef515295bdbdd6ebb33983a4784be1c
if [ -s "$hpa_region_table_path" ] && [ -s "$hpa_cluster_type_table_path" ] \
  && ! PYTHONPATH=. python experiments/check_hpa_downloads.py --region-table "$hpa_region_table_path" --cluster-type-table "$hpa_cluster_type_table_path"; then
  printf '%s\t-\t-\t-\tUNREADABLE\n' "$hpa_cluster_type_table_path" >> "$report_path"
fi
# Human Protein Atlas: the single-nucleus brain data per cluster (832 clusters, read counts and nCPM), a build input since
# 12 December 2026 (decision 9.155 (15), ruled 7 December 2026): graph/siletti_cluster_classes.py takes HPA's own
# normalisation from it (the gene-wise median of the clusters' counts per million and the constant of the factor) to
# put the atlas-derived classes on HPA's scale. Pinned to HPA version 26.0, the file that version's data page lists
# under "Cluster data" (href /download/tsv/rna_single_nuclei_brain_cluster.tsv.zip on
# www.proteinatlas.org/humanproteome/brain/cell+type/data, read 7 December 2026; zip member dated 10 November 2026;
# 137,418,840 bytes). The site's robots file disallows only staining and intensity images (read 7 December 2026), so
# the download needs no exception. The reader refuses any other bytes
# (siletti_cluster_classes.HPA_BRAIN_CLUSTER_SHA256): a later release needs HPA's method reproduced on it first (row
# 9.155), so the class step would refuse a DRIFT here; the check below reports it UNREADABLE at once, so this script
# exits 1 at its end and scripts/rebuild_data_layer.sh stops at the raw fetch, before the class step.
hpa_brain_cluster_table_path="$raw_directory/hpa/rna_single_nuclei_brain_cluster/rna_single_nuclei_brain_cluster.tsv.zip"
fetch "$hpa_brain_cluster_table_path" "https://www.proteinatlas.org/download/tsv/rna_single_nuclei_brain_cluster.tsv.zip" 6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6
if [ -s "$hpa_brain_cluster_table_path" ] \
  && ! PYTHONPATH=. python experiments/check_hpa_downloads.py --brain-cluster-table "$hpa_brain_cluster_table_path"; then
  printf '%s\t-\t-\t-\tUNREADABLE\n' "$hpa_brain_cluster_table_path" >> "$report_path"
fi

# GEO GSE100472, six human pineal glands (RNA-seq; Bozinoski, Klein, Mason and Coon, NICHD): the pineal class of
# decision 9.76 (graph/peripheral_cell_classes.py), which GTEx and the Human Protein Atlas do not sample. NOT fetched
# here: GEO refuses automated readers (ftp.ncbi.nlm.nih.gov disallows every path, www.ncbi.nlm.nih.gov disallows
# /geo/download, and the series page answers with a check that the visitor is human). The owner downloaded the four
# files from https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE100472 on 21 October 2026 and they sit in
# data/raw/geo/GSE100472/ with a .pin.json beside each (bytes, sha256, time; docs/data_sources.md): the NCBI-generated
# raw counts GSE100472_raw_counts_GRCh38.p13_NCBI.tsv.gz, the annotation Human.GRCh38.p13.annot.tsv.gz, the series
# matrix and the submitters' FPKM table (a cross-check only). A container without them builds the classes without the
# pineal, and the build summary says so. The FANTOM5 table of Expression Atlas E-MTAB-3358 that filled the column on
# 20 October 2026 is no longer fetched (docs/data_sources.md records why).

# GEO GSE217837 (Kang et al. 2023, Genome Medicine, doi:10.1186/s13073-023-01179-2): single-cell and single-nucleus
# RNA-seq of the same human islets side by side, plus islets grafted in vivo, the islet check of the TPM-to-nCPM
# conversion (item 37, 19 November 2026). ftp.ncbi.nlm.nih.gov disallows every path in its robots file; these three
# files are fetched under the exception in CLAUDE.md "Reading sources" for a data file its provider published for
# download: the addresses are the "Supplementary file" links of the series page, which the owner read off that page
# and gave on 19 November 2026. GEO's series page itself stays unread (it answers with a check that the visitor is human).
fetch "$raw_directory/geo/GSE217837/GSE217837_scRNA_count_matrix.csv.gz" "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE217nnn/GSE217837/suppl/GSE217837%5FscRNA%5Fcount%5Fmatrix%2Ecsv%2Egz" 7431fbad604e919b955a3b9f328c992be889a3b96326eb621c3d4dd50ce2b363
fetch "$raw_directory/geo/GSE217837/GSE217837_snRNA_count_matrix.csv.gz" "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE217nnn/GSE217837/suppl/GSE217837%5FsnRNA%5Fcount%5Fmatrix%2Ecsv%2Egz" 6bb5bff54c69447886a0d9a0b7efc87afafc5aab060b982f73d3d9b3d9f7d0fb
fetch "$raw_directory/geo/GSE217837/GSE217837_graft_vivo_snRNA_count_matrix.csv.gz" "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE217nnn/GSE217837/suppl/GSE217837%5Fgraft%5Fvivo%5FsnRNA%5Fcount%5Fmatrix%2Ecsv%2Egz" a85f71aa43be66a294edc980b9f53f44c1a25986fbdcd8b11cea74fe2c1f7625

# The adult human brain atlas's genes x clusters aggregate (Siletti et al. 2023, PMID 37824663; the authors' Dropbox link
# from the README of github.com/linnarsson-lab/adult-human-brain): mean UMI per nucleus for 59,480 genes in the 461
# clusters, read by graph/siletti_cluster_classes.py for the classes that stay atlas-derived under decision 9.155 (15):
# serotonergic (cluster 397) and medial habenula (334) of amendment item 37b, and the 31 nuclei of cluster 314 that
# purkinje_neuron takes beside HPA's 11 (9.155 (13)). From 21 October to 4 December 2026 it was the source of the
# noradrenergic_neuron class (cluster 398, decision 9.76), which is HPA's own type since 9.155 (9).
# 307,900,862 bytes. The file states no licence of its own; the same data on CZ CELLxGENE is CC BY 4.0 (docs/data_sources.md).
# Dropbox's robots file disallows /scl/ for every reader it does not name (read 26 October and 28 November 2026); the
# file is fetched under the exception in CLAUDE.md "Reading sources" for a data file its provider published for
# download.
fetch "$raw_directory/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom" "https://www.dropbox.com/scl/fi/tptj8x85e2cxqeycfiuv2/adult_human_20221007_Pool_Clean.agg.loom?rlkey=ou88fbu0exgn6okh4h3hrqfub&st=4p0jfd91&dl=1" 98e60952faecbdefd9d3461fef9930b1f158be2c8dc3dd0d8887243d213ae129

# Orphadata product 6: gene-disease association types.
fetch "$raw_directory/orphadata/en_product6.xml" "https://www.orphadata.com/data/xml/en_product6.xml"
# Orphadata product 1, the disorders with their OMIM mappings (E, NTBT, BTNT): carries a typed mechanism to the same
# disease's OMIM record (decision 9.54, evidence/allele_mechanisms.py). CC BY 4.0, stated in the file's own header.
fetch "$raw_directory/orphadata/en_product1.xml" "https://www.orphadata.com/data/xml/en_product1.xml" df8d562a0c6011af36a74eb4000ce81ca7d723e8031010819fb71727c0962bbb
# Gene2Phenotype, all panels: the second source of a disease's mechanism where Orphanet types none (decision 9.54).
# The endpoint is the one G2P's Data Download page gives ("curl -L -o AllG2P.csv
# https://www.ebi.ac.uk/gene2phenotype/api/panel/all/download"); its robots file admitted it on 17 October 2026, while
# the static release directory on ftp.ebi.ac.uk is closed to automated readers and is not used. The download is made
# on the fly, so a later fetch reports DRIFT against the recorded hash. CC BY 4.0, read on G2P's responsible-handover page.
fetch "$raw_directory/gene2phenotype/G2P_all_panels.csv" "https://www.ebi.ac.uk/gene2phenotype/api/panel/all/download" 6c93384ddec85532a6d0881756d31a45077fe2bda61a9d259a800a5c6125f5d9

# Phenopacket Store, release 0.1.27 (github.com/monarch-initiative/phenopacket-store, tag 0.1.27 at commit 3f36198 of
# 9 June 2026): the case-level phenotypes of decision 9.92, read in place by experiments/build_phenopacket_counts.py.
# BSD-3-Clause, read in the LICENSE file at the tag. A release asset is fixed by its tag, so DRIFT here means the asset
# was replaced.
fetch "$raw_directory/phenopacket_store/all_phenopackets.zip" "https://github.com/monarch-initiative/phenopacket-store/releases/download/0.1.27/all_phenopackets.zip" d0c70005bb09b87035087516252b6b539fbc0415be7c664b73c9cde7eedf205a

# Open Targets target safety curation (github.com/opentargets/curation, directory target_safety, at commit
# 1ddf04e7c998bf599746777a3c022b97e1c6888f of 17 September 2026, the commit docs/alternative_sources.md records as
# 1ddf04e with adverse_effects.tsv at 4,939 rows and 668,163 bytes). Apache License 2.0, read in the LICENSE file at
# that commit on 24 November 2026. experiments/scope_open_targets_symptom_labels.py reads both files and writes the
# curated statements that scripts/rebuild_data_layer.sh passes to the evidence assembler as
# --open-targets-scoped-rows (amendment item 12d, decision 8.5). Until 24 November 2026 no script fetched them, so a
# new container could not build the class. An address by commit is fixed, so DRIFT here means the file changed under it.
open_targets_curation_url="https://raw.githubusercontent.com/opentargets/curation/1ddf04e7c998bf599746777a3c022b97e1c6888f/target_safety"
fetch "$raw_directory/opentargets_curation/adverse_effects.tsv" "$open_targets_curation_url/adverse_effects.tsv" 4dc79e2ede729feed3e913ee6a901a72ace55165ef903601bd45a8a09f821615
fetch "$raw_directory/opentargets_curation/secondary_pharmacology.json" "$open_targets_curation_url/secondary_pharmacology.json" 4a6dcf6b9d12b9d25c854b55cdf83c0cf25723c23002c74cf745ae76ece01844

# OnSIDES v3.1.1 release asset (84,862,297 bytes recorded in docs/alternative_sources.md). The builds read parquet
# tables under data/raw/onsides/v3.1.1/parquet; scripts/convert_onsides_to_parquet.py makes them from this archive.
fetch "$raw_directory/onsides/v3.1.1/onsides-v3.1.1.zip" "https://github.com/tatonetti-lab/onsides/releases/download/v3.1.1/onsides-v3.1.1.zip"

# ESM-2 esm2_t12_35M_UR50D weights and contact regression.
fetch "$raw_directory/esm/esm2_t12_35M_UR50D.pt" "https://dl.fbaipublicfiles.com/fair-esm/models/esm2_t12_35M_UR50D.pt" 7f21e80e61d16a71735163ef555d3009afb0c98da74c48e29df08606973cc55e
fetch "$raw_directory/esm/esm2_t12_35M_UR50D-contact-regression.pt" "https://dl.fbaipublicfiles.com/fair-esm/regression/esm2_t12_35M_UR50D-contact-regression.pt" 16641e05d830d0ce863dd152dbb8c2f3ddfa3c3ec2a66080152c8abad01d8585

# HGNC complete set, from the monthly archive copy that carries the pinned hash. The rolling URL the gene identifier
# map downloads from served a later file on 10 October 2026 (16,973,159 bytes against the pinned 16,963,116), and the
# map keeps a cached file that has a pin beside it, so fetching the archive copy first is what keeps the pin.
fetch "$raw_directory/hgnc/hgnc_complete_set.txt" "https://storage.googleapis.com/public-download-files/hgnc/archive/archive/monthly/tsv/hgnc_complete_set_2026-10-02.txt" 2b4224ea847df2fc6982f5b2a52804c5d92fbb8810b134afb636f6029452dc03
if [ ! -s "$raw_directory/hgnc/hgnc_complete_set.pin.json" ]; then
  python3 - "$raw_directory/hgnc" <<'PIN'
import hashlib, json, sys
from pathlib import Path
hgnc_path = Path(sys.argv[1]) / "hgnc_complete_set.txt"
pin = {"url": "https://storage.googleapis.com/public-download-files/hgnc/archive/archive/monthly/tsv/hgnc_complete_set_2026-10-02.txt",
       "last_modified": "Fri, 02 Oct 2026 13:44:59 GMT", "content_length": hgnc_path.stat().st_size,
       "sha256": hashlib.sha256(hgnc_path.read_bytes()).hexdigest(), "row_count": sum(1 for _ in hgnc_path.open()) - 1}
(Path(sys.argv[1]) / "hgnc_complete_set.pin.json").write_text(json.dumps(pin, indent=2))
PIN
fi

# HGNC gene-group tables, the group names and the parent-child hierarchy, for the node classes the graph explorer's
# export writes (experiments/export_explorer_files.py); same provider and licence as the complete set above. These are
# rolling addresses with no monthly archive copy, so the hashes are the files read on 14 December 2026 and a later file
# is reported as DRIFT.
fetch "$raw_directory/hgnc/genefamily/family.csv" "https://storage.googleapis.com/public-download-files/hgnc/csv/csv/genefamily_db_tables/family.csv" 919f6d3ea0cb990671fbe82cdd434837b044d9448e143f5d2edad9f9b619fd46
fetch "$raw_directory/hgnc/genefamily/hierarchy.csv" "https://storage.googleapis.com/public-download-files/hgnc/csv/csv/genefamily_db_tables/hierarchy.csv" 66e806912544ec5cf398e4c1c40206caf6d4f7e78eecc89cefa1254acd3c0004

# UniProt reviewed human proteins whose cofactor annotation names Mn(2+) (ChEBI 29035), for the manganese variant
# (experiments/build_manganese_graph_variant.py). The old container held this file with no script behind it; the
# query below returned 281 entries on release 2026_03, which is the 93 requiring manganese alone plus the 188
# accepting it among other metals that the variant's summary records.
fetch "$raw_directory/uniprot/uniprot_human_manganese_cofactor.tsv.gz" "https://rest.uniprot.org/uniprotkb/stream?query=(organism_id:9606)%20AND%20(reviewed:true)%20AND%20(cc_cofactor_chebi:%22CHEBI:29035%22)&fields=accession,gene_primary,cc_cofactor,cc_subcellular_location&format=tsv&compressed=true"

# --- sources added 15 October 2026 for the evidence tiers, the negatives and the new modalities (docs/data_sources.md) ---
# IntAct's curated negative interactions (PSI-MITAB; the pairs curators recorded as not interacting). 5,178,956 bytes on
# 14 January 2026. CC BY 4.0, verified in the provider's paper (del Toro et al. 2022, doi 10.1093/nar/gkab1006;
# docs/data_sources.md quotes the sentence). The robots file of ftp.ebi.ac.uk disallows every
# path for every reader; this fetch and the IMPC ones below are kept on the owner's ruling of 22 October 2026, "don't
# refuse FTP from EBI" (CLAUDE.md). Most of the file's records are isoform-specific, and
# mechanistic_pathway_learning/graph/edge_negatives.py keeps the isoform of each (decision 9.88).
# Pinned by SHA-256 since 28 December 2026 (the owner: "Pin them please"), after the sweep of that day found this
# file under docs/generated/physiology_audit.md with no hash. The path is IntAct's "current", so a DRIFT line means
# the release moved, which is expected; see the note on the OmniPath fetch above for what to do with one. Measured
# on 28 December 2026 at 986 lines.
fetch "$raw_directory/intact/intact_negative.txt" "https://ftp.ebi.ac.uk/pub/databases/intact/current/psimitab/intact_negative.txt" 3c3880139d256aad93a0d7518090fb8f4d554791edfb2df6836ab36d246fccee

# IUPHAR/BPS Guide to PHARMACOLOGY: the two public CSV exports the drug-target re-derivation reads
# (mechanistic_pathway_learning/perturbation/gtopdb_drug_targets.py). ODbL for the database, CC BY-SA 4.0 for the
# contents, read on https://www.guidetopharmacology.org/about.jsp on 15 October 2026. The files are rebuilt by the
# provider with each release (no tag), so the row count is the only check.
# the directory name every reader expects (gtopdb_drug_targets.GTOPDB_DIRECTORY and four scripts); the fetch of
# 15 October wrote data/raw/gtopdb, which no reader looks in, so tests/test_gtopdb_drug_targets.py kept skipping
fetch "$raw_directory/gtopdb_2026/interactions.csv" "https://www.guidetopharmacology.org/DATA/interactions.csv"
fetch "$raw_directory/gtopdb_2026/ligands.csv" "https://www.guidetopharmacology.org/DATA/ligands.csv"
fetch "$raw_directory/gtopdb_2026/ligand_id_mapping.csv" "https://www.guidetopharmacology.org/DATA/ligand_id_mapping.csv"

# IMPC: the knockout phenotype assertions (significant hits) and the full statistical results, which hold the
# non-significant tests as well, so a tested-but-not-hit knockout is a measured negative at the test's power. CC BY 4.0
# ("IMPC data is freely available to download and use", https://www.mousephenotype.org/about-impc/accessing-the-data/,
# read 15 October 2026). Pinned to release 24.0 (the files of 16 March 2026; "latest" pointed at it on 16 October 2026 and moves).
fetch "$raw_directory/impc/README.md" "https://ftp.ebi.ac.uk/pub/databases/impc/all-data-releases/release-24.0/results/README.md"
fetch "$raw_directory/impc/genotype-phenotype-assertions-ALL.csv.gz" "https://ftp.ebi.ac.uk/pub/databases/impc/all-data-releases/release-24.0/results/genotype-phenotype-assertions-ALL.csv.gz"
fetch "$raw_directory/impc/statistical-results-ALL.csv.gz" "https://ftp.ebi.ac.uk/pub/databases/impc/all-data-releases/release-24.0/results/statistical-results-ALL.csv.gz"

# --- sources added 22 October 2026 for the negative edge observations of decision 9.91 (docs/data_sources.md) ---
# HuRI and Lit-BM (Luck et al. 2020) from interactome-atlas.org, whose download page states "The data and web portal are
# made available to the public under the CC BY 4.0 license". Files of 9 March 2020; 1,681,536 and 430,112 bytes.
# graph/huri_tested_space.py; experiments/measure_binds_resource_precision.py.
fetch "$raw_directory/huri/HuRI.tsv" "https://interactome-atlas.org/data/HuRI.tsv" 4cdf94366ff6e23e71ef9ec81922e85b2b3a1fb08e938f7b00d86c027cf1ecd6
fetch "$raw_directory/huri/Lit-BM.tsv" "https://interactome-atlas.org/data/Lit-BM.tsv" f39c9c4b8a372286c3eca77d0ff651d837a643d32235eae866daae082663391d
# Genome-wide Perturb-seq in K562 (Replogle et al. 2022): the gemgroup z-normalised pseudo-bulk table, 374,587,922 bytes
# (figshare plus 20029387, file 35773217, CC BY 4.0; the provider's md5 a3dfaa94ea8724217f5ecb1e14a5f0c8). The single-cell
# tables are 10 to 66 GB and are not read. graph/perturbseq_responses.py.
fetch "$raw_directory/replogle2022/K562_gwps_normalized_bulk_01.h5ad" "https://ndownloader.figshare.com/files/35773217" 37e48c474d8b5dead4151f96ea8f5fe7bbe6beb10eeea48685b740c3f74490a2
# ChEMBL 37 from the EBI FTP (the owner, 22 October 2026: "don't refuse FTP from EBI"): the licence file, the UniProt to
# target mapping and UniChem's ChEMBL to ChEBI mapping (src1src7, rolling: a later fetch reports DRIFT). The activity
# records themselves are fetched per graph by experiments/fetch_chembl_edge_activities.py from ChEMBL's web service.
fetch "$raw_directory/chembl_37/LICENSE" "https://ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/releases/chembl_37/LICENSE" f0c22ca33207ad8a85129a71f1454fcf8f2f71c99e68da5da01538210fa3ffba
fetch "$raw_directory/chembl_37/chembl_uniprot_mapping.txt" "https://ftp.ebi.ac.uk/pub/databases/chembl/ChEMBLdb/releases/chembl_37/chembl_uniprot_mapping.txt" 5b21436984a41e31bfe178d807544c7ece4649303c397d461c14a61f27f6d082
fetch "$raw_directory/chembl_37/src1src7.txt.gz" "https://ftp.ebi.ac.uk/pub/databases/chembl/UniChem/data/wholeSourceMapping/src_id1/src1src7.txt.gz" 7974d208a415188f3190ac7cac5c976e35e4c8c59c4c88f607c4af4f5a3432c2
# Negatome 2.0 (Blohm et al. 2014) is NOT fetched here: its host, iegext02.helmholtz-munich.de/proj/ppi/negatome/,
# answered every request of 22 October 2026 with a gateway 502 and the older mips.helmholtz-muenchen.de address with a
# certificate that does not verify (docs/data_sources.md lists every route tried). graph/negatome_negatives.py reads the
# pair files (manual.txt, manual_stringent.txt, pdb.txt, pdb_stringent.txt and the like) from data/raw/negatome/ once
# they are placed there by hand, with a .pin.json beside each. The GO annotation file the NOT rules read
# (goa_human.gaf.gz) is fetched by experiments/fetch_node_descriptor_sources.py.

# --- sources added 24 October 2026: mouse report sources beyond IMPC (decision 9.93) ---
# MGI's genotype-phenotype annotations and allele attributes (evidence/mgi_mouse_phenotypes.py). "MGI data and
# annotations are licensed under a Creative Commons Attribution 4.0 International License (CC-BY)"
# (https://www.informatics.jax.org/mgihome/other/copyright.shtml, read 24 October 2026). MGI regenerates these reports
# with each data load and keeps no dated copy, so the pin is the SHA-256 of the files read on 24 October 2026 (16:26
# UTC); a later fetch reports DRIFT and the measurement record of 9.93 is then history. The host served no robots file
# on 24 October 2026.
fetch "$raw_directory/mgi/MGI_PhenoGenoMP.rpt" "https://www.informatics.jax.org/downloads/reports/MGI_PhenoGenoMP.rpt" 952b04f1ba1bd588837559d7e6c4bac5c5082bbc5cab47e34d7b741191d599cc
fetch "$raw_directory/mgi/MGI_PhenotypicAllele.rpt" "https://www.informatics.jax.org/downloads/reports/MGI_PhenotypicAllele.rpt" ef322cdf1dab83ea33f7660683b7e60f91c5e4d31abb7595ee438ee038cbdb60
# The Mammalian Phenotype ontology by its release tag, the same bytes as MGI's MPheno_OBO.ontology of 24 October 2026
# ("data-version: releases/2026-09-23/mp.obo"); CC BY 4.0 on the same MGI page.
fetch "$raw_directory/mgi/mp.obo" "https://github.com/mgijax/mammalian-phenotype-ontology/releases/download/v2026-09-23/mp.obo" 93bacc7a9731aec917377cf8d8f95e22b12e61d7665d180ce2d2a17d195728d3
# SFARI Gene's mouse-model pages have no versioned download, so they are read page by page through
# experiments/read_public_page.py (robots rules and checks that the visitor is human respected) and pinned by SHA-256
# in data/raw/sfari/manifest.tsv; the release they name (2026 Q2 on 24 October 2026) is in manifest.json.
PYTHONPATH=. python experiments/fetch_sfari_mouse_models.py --output-dir "$raw_directory/sfari" \
  || printf '%s\t0\t-\t-\tFAILED\n' "$raw_directory/sfari/manifest.tsv" >> "$report_path"

# --- sources added 24 October 2026: species beyond mouse (decision 9.94; evidence/cross_species_reports.py) ---
# Alliance of Genome Resources 9.0.0 orthology, stringent filter ("Most Alliance data is available under CC0 1.0
# Universal (Public Domain Dedication).", registry.opendata.aws/alliance-genome-resources, read 24 October 2026).
fetch "$raw_directory/alliance/ORTHOLOGY-ALLIANCE_COMBINED.tsv.gz" "https://fms.alliancegenome.org/download/ORTHOLOGY-ALLIANCE_COMBINED.tsv.gz" 977ad252878d25a6cf486a9054448feff0e308e83e2fe5d6e8b6ec31c45491d4
# RGD rat gene to MP annotations ("!date-generated: 2026-07-25"); CC BY 4.0 per Bioregistry (RGD's own citing page is
# closed to automated readers by its robots file). Rolling: a later fetch reports DRIFT.
fetch "$raw_directory/rgd/rattus_genes_mp" "https://download.rgd.mcw.edu/data_release/annotated_rgd_objects_by_ontology/rattus_genes_mp" 5a7847e153878ecd018719bc033bcaddb9b1a72cd1f57e448cc6779eba0fa97b
# FlyBase release FB2026_03 genotype to phenotype file; CC BY 4.0 ("All annotations and data produced by FlyBase that
# are accessible from flybase.org are distributed under a Creative Commons Attribution 4.0 International License").
fetch "$raw_directory/flybase/genotype_phenotype_data_fb_2026_03.tsv.gz" "https://s3ftp.flybase.org/releases/current/precomputed_files/alleles/genotype_phenotype_data_fb_2026_03.tsv.gz" 57468fbce2ad4a26809926041fc440c2b3e074a68f9804308fde364ea83f5aec
# ZFIN's Fish with Abnormal and Normal Phenotypes and Fish Components (the downloads of 23 October 2026); CC BY 4.0
# ("ZFIN data and data annotations are licensed under a Creative Commons Attribution 4.0 International License").
# Rolling: a later fetch reports DRIFT.
# zfin.org's certificate chains to emSign Root CA - G1, which the container's trust store lacks: Ubuntu's
# ca-certificates 20260816ubuntu0.24.04.2 ships the root, but its file is missing in the container and
# /etc/ca-certificates.conf deselects it (read 28 November 2026), so curl cannot verify zfin.org with the default
# bundle. The owner asked on 4 November 2026 that it be trusted again ("add those ZFIN back to the trusted
# certificates please"); it is trusted for these two fetches alone, from configs/tls/emsign_root_ca_g1.pem (its
# provenance is in the file) and only when its fingerprint matches the pin here.
zfin_trust_anchor="configs/tls/emsign_root_ca_g1.pem"
zfin_trust_anchor_fingerprint="40:F6:AF:03:46:A9:9A:A1:CD:1D:55:5A:4E:9C:CE:62:C7:F9:63:46:03:EE:40:66:15:83:3D:C8:C8:D0:03:67"
if zfin_ca_bundle="$(bundle_with_trust_anchor "$zfin_trust_anchor" "$zfin_trust_anchor_fingerprint")"; then
  fetch "$raw_directory/zfin/phenotype_fish.txt" "https://zfin.org/downloads/phenotype_fish.txt" a71bfd55b8774b218eb5d4c5dbd4865320b9a8d01eed4b2ec94acc137b61dd6b "$zfin_ca_bundle"
  fetch "$raw_directory/zfin/fish_components_fish.txt" "https://zfin.org/downloads/fish_components_fish.txt" 962f9ef4c0644b9a51a19fae04fc4e4e2a6733013d3c3d2cdb5bd81a9014b1dc "$zfin_ca_bundle"
  rm -f "$zfin_ca_bundle"
else
  for zfin_file in phenotype_fish.txt fish_components_fish.txt; do
    printf '%s\t0\t-\t-\tFAILED\n' "$raw_directory/zfin/$zfin_file" >> "$report_path"
  done
fi
# WormBase WS298 from EBI's FTP mirror: downloads.wormbase.org answered with a check that the visitor is human on 24
# October 2026, a refusal this project respects; the EBI FTP host is read on the owner's ruling "don't refuse FTP from EBI".
fetch "$raw_directory/wormbase/phenotype_association.WS298.wb" "https://ftp.ebi.ac.uk/pub/databases/wormbase/releases/WS298/ONTOLOGY/phenotype_association.WS298.wb" 3459ca02779b93557a5fde3c58c978036f0c5e0e943affebfe2b3b6b89b034ab
fetch "$raw_directory/wormbase/phenotype_ontology.WS298.obo" "https://ftp.ebi.ac.uk/pub/databases/wormbase/releases/WS298/ONTOLOGY/phenotype_ontology.WS298.obo" ac8fae2c31975d77b1b32b7e2a531df2d4d8491dd510b363b22ac3ec19668e85
# ChEMBL's rat catalepsy assays and their activities, page by page through experiments/read_public_page.py. The fetcher
# writes its three files only after every page has been read, so a failed run leaves the copy fetched before untouched.
# That copy is of a numbered ChEMBL release (its manifest's chembl_release), so when ChEMBL's API answers with an error
# a held copy is kept and reported KEPT rather than FAILED, and the rebuild goes on (5 November 2026: the API answered
# HTTP 500 on two of three rebuild launches that day, each stopping a stage that never reads these files). With no
# copy held, the failure stays FAILED.
rat_behaviour_manifest="$raw_directory/chembl_rat_behaviour/manifest.json"
if ! PYTHONPATH=. python experiments/fetch_chembl_rat_behaviour.py --output-dir "$raw_directory/chembl_rat_behaviour"; then
  if [ -s "$rat_behaviour_manifest" ]; then
    echo "kept the copy fetched before ($rat_behaviour_manifest): ChEMBL's API answered with an error"
    printf '%s\t%s\t-\t-\tKEPT\n' "$rat_behaviour_manifest" "$(stat -c %s "$rat_behaviour_manifest")" >> "$report_path"
  else
    printf '%s\t0\t-\t-\tFAILED\n' "$rat_behaviour_manifest" >> "$report_path"
  fi
fi
# The Fenckova et al. 2019 supplement (mmc2.xlsx, sheets S1 to S5 and S7) is not fetched (ars.els-cdn.com disallows
# automated readers and PMC answers its copy with a check that the visitor is human): the owner supplied it on 24 October
# 2026; place it at data/raw/fenckova_2019/mmc2.xlsx (sha256 f020b26750de9980b6d727e700664dc90d6b96a79a8eb4e33245c8b43dd7d913).

if [ "$with_cellxgene" = "yes" ]; then
  # Adult human brain atlas dissections holding cluster 395 (Siletti et al. 2023; CELLxGENE collection
  # 283d65eb-dd53-496d-adb7-7570c7caa443), read by experiments/build_dopaminergic_expression.py, which no build step runs
  # since 4 December 2026 (the dopaminergic class is HPA's own type, decision 9.155 (8)). The identifiers docs/data_sources.md lists are dataset version ids, which
  # name one immutable file each, and the file is served under that id. docs/data_sources.md records the first 16 hex
  # digits of each SHA-256, so those are compared here and printed, since fetch() compares whole digests only.
  declare -A dissection_versions=(
    [dissection_sn_rn]="0beb5c17-8951-4e94-a5d9-9b8e13784395:96b6f96d706317a6"
    [dissection_sn]="2de1ee2f-d82a-4bea-9288-bae4ea063138:b879112e04a3eedb"
    [dissection_pag_dr]="5b5716d6-8900-478c-824d-3cc7bf2c99ce:4460667030694cd4"
    [dissection_pag]="0405d1d6-dd88-49d6-9aac-fdb6699612cd:7be3ae310f3e70df"
  )
  for dissection_name in dissection_sn_rn dissection_sn dissection_pag_dr dissection_pag; do
    version_identifier="${dissection_versions[$dissection_name]%%:*}"
    recorded_prefix="${dissection_versions[$dissection_name]##*:}"
    dissection_path="$raw_directory/siletti_cellxgene/$dissection_name.h5ad"
    fetch "$dissection_path" "https://datasets.cellxgene.cziscience.com/$version_identifier.h5ad" || continue
    measured_prefix="$(sha256sum "$dissection_path" | cut -c1-16)"
    if [ "$measured_prefix" = "$recorded_prefix" ]; then
      echo "  sha256 prefix $measured_prefix matches the recorded one"
    else
      echo "  DRIFT: sha256 prefix $measured_prefix, recorded $recorded_prefix" >&2
      printf '%s\t-\t%s\t%s\tDRIFT\n' "$dissection_path" "$measured_prefix" "$recorded_prefix" >> "$report_path"
    fi
  done
  # The files holding cluster 400, the forebrain cholinergic neurons, for the cholinergic classes split from it: two
  # (striatal and basal forebrain) as the owner ruled on 16 November 2026, three since (striatal, NGFR-negative basal
  # forebrain and NGFR-positive basal forebrain; amendment item 37b, docs/preregistration.md): the Splatter supercluster file, which holds all 769 of the
  # cluster's nuclei and which graph/siletti_cluster_classes.py sums the three classes from (since 4 December 2026),
  # and the eleven dissections that hold any of them, for the cross-check of the subcluster split against anatomy
  # ("use all eleven"). Served from datasets.cellxgene.cziscience.com by immutable dataset version id.
  # The ids were read on 16 November 2026 from the collection listing of api.cellxgene.cziscience.com, a host the owner
  # ruled a requested block later that day (experiments/read_public_page.py, REQUESTED_BLOCK_HOSTS); the files are
  # data files the provider publishes for download, so CLAUDE.md's exception for a pinned script download covers them.
  # Licence: CC BY 4.0 on CELLxGENE, by its data submission policy; the Allen Institute lists the same atlas under
  # CC BY-NC 4.0 in its own S3 release, which is not fetched here. Both verified 28 November 2026; which of the two
  # governs these files is left open for the owner (docs/data_sources.md, their row; docs/label_source_review.md
  # section 47.3).
  declare -A cholinergic_versions=(
    [supercluster_splatter]="c4a41c58-06df-47a6-96cf-24c930d7de47:37d97ae58bb007a8"
    [dissection_si]="b96a3b7a-fd57-4e6b-bbbb-d7472f5fab75:36061e91bd1c0454"
    [dissection_bnst]="76b2a022-ee9e-486a-a1e8-9c694fc68d85:7121eb482bec8065"
    [dissection_hthpo]="a7fa6631-1c0c-44b7-9acf-d096909223d6:a951a147f78e1e3a"
    [dissection_nac]="68668a7b-bf41-42ce-8756-41979eb8377b:e755a5d197ad4c37"
    [dissection_cab]="defe49cc-ccee-42ca-9251-a6ec33f11b65:44545219fd42802e"
    [dissection_gpe]="14a1aeeb-0b9f-48d1-b14d-a912f479e2fc:2d73e6c3d721ba03"
    [dissection_pu]="99a7f50b-40a2-4ac6-8d74-3b1cefe5dcfe:ebbabc190cf37d3b"
    [dissection_aon]="d7f9e68a-e253-4ceb-ae6b-7870fdef7f07:4a2f7e73f865e159"
    [dissection_cmn]="087cb570-932a-4096-8b65-de6778dc29d9:18d791d85921cddb"
    [dissection_cen]="3fe49186-e665-4999-bc7b-2cff4d5bf817:18c76e45cd12c4d9"
    [dissection_sep]="816e6677-96a8-4c9f-90cd-833c71c468c5:2b50c5c139d20da1"
  )
  for dissection_name in "${!cholinergic_versions[@]}"; do
    version_identifier="${cholinergic_versions[$dissection_name]%%:*}"
    recorded_prefix="${cholinergic_versions[$dissection_name]##*:}"
    dissection_path="$raw_directory/siletti_cellxgene/$dissection_name.h5ad"
    fetch "$dissection_path" "https://datasets.cellxgene.cziscience.com/$version_identifier.h5ad" || continue
    measured_prefix="$(sha256sum "$dissection_path" | cut -c1-16)"
    if [ "$measured_prefix" = "$recorded_prefix" ]; then
      echo "  sha256 prefix $measured_prefix matches the recorded one"
    else
      echo "  DRIFT: sha256 prefix $measured_prefix, recorded $recorded_prefix" >&2
      printf '%s\t-\t%s\t%s\tDRIFT\n' "$dissection_path" "$measured_prefix" "$recorded_prefix" >> "$report_path"
    fi
  done
fi

echo "report: $report_path"
if grep -q -P '\t(FAILED|SHORT|UNREADABLE)$' "$report_path"; then
  exit 1
fi
