declare module 'virtual:reviewed-listings' {
  const articles: Record<string, { blocks: string[]; file: string; text: string; row: number }[]>
  export default articles
}

declare module 'virtual:listing-routes' {
  const routes: Record<string, string>
  export default routes
}
