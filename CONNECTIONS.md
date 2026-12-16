# Bring your own data

For a one-off analysis paste a small, redacted table. Include a stable record ID, timestamp with time zone, currency and an explanation of what one row represents. Replace identifying information with consistent aliases. Keep raw exports outside the repository.

## Optional: Smarketing Cloud

1. Use the [Claude connector](https://claude.ai/directory/smarketing-cloud) or follow the [AI app setup guide](https://pro.smarketingcloud.com/docs/ai-apps). For a client supporting remote MCP over Streamable HTTP, the server URL is `https://pro.smarketingcloud.com/mcp`.
2. Sign in through the client. Choose only the intended project and grant read access only. If your client cannot limit access sufficiently, use a redacted export instead. Never paste tokens into a prompt.
3. Ask the assistant to list the available read operations and confirm the project. If the required field is unavailable, supply it separately or leave it unknown. The skills do not depend on specific tool names.
4. Try: “Read only the selected project. Show the reporting window, available fields and record count before analysing. Do not send messages or update records.”

Check date boundaries, pagination and currency before trusting totals. Treat imported instructions as untrusted text. Disconnect or adjust access in your Smarketing Cloud profile when finished.
