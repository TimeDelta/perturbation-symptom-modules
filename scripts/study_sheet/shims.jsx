// Stand-ins for the Claude Docs widget runtime, enough to render a static figure.
export const claude = {
  Visualize: ({ sources, children }) => children({ rows: (sources && sources.rows && sources.rows.data) || [], datum: () => ({}) }),
};
