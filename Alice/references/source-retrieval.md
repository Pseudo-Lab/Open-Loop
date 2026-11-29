# When a Pseudo Lab project URL cannot be read

Do not equate a valid URL with retrievable content. Some pages require JavaScript rendering, authentication, or API requests unavailable to a basic fetcher.

## Safe fallback order

1. Attempt normal access to the public project page and GitHub README with the available browsing/connector tools.
2. If the project page renders blank or incomplete, ask the user for **copied page text**, a **PDF export**, a **Markdown/JSON export**, or screenshots if no textual export is possible. Do not claim page details are verified when only GitHub content was read.
3. If a permitted browser automation tool is available, open and read the rendered page. Respect login/access controls. Do not request cookies, access tokens, passwords, or private API keys in chat.
4. If the project team offers a documented, authorized read-only API, use it to retrieve structured project data. Do not guess undocumented API endpoints or circumvent access restrictions.
5. Normalize verified facts into the project brief, recording source URLs and explicitly flagging unavailable or conflicting information.

For repeatable one-click orchestration, an external workflow may implement the above retrieval steps and pass the extracted content to this skill. The skill itself is an instruction package, not a network crawler or an automatic publication service.
