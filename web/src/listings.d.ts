declare module 'virtual:reviewed-listings' {
  const articles: Record<string, { blocks: string[]; file: string; text: string; row: number }[]>
  export default articles
}
