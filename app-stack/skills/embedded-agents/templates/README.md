# Embedded agent templates

Copy the files you need into your own app. They are starting points, not a package.
Nothing here imports a vendor SDK. You supply three adapters: a model provider,
a session store, and an audit sink. The route handler shows the server shape.
The card and dialog show the client shape.

## Adapt in this order

1. Copy `types.ts`, `config.ts`, `errors.ts`, and `redact.ts`.
2. Implement `ModelProvider` in `provider.ts` with your chosen provider.
   Read the API key on the server only. Never send it to the browser.
3. Replace the in-memory session store and audit log with your database.
4. Register your tools in `tool-registry.ts`. Mark irreversible tools.
   The runner stops and asks for confirmation before it runs them.
5. Set a cost cap in `config.ts` before you invite real users.
6. Wire `route.ts` to your framework route. It uses standard Request and
   Response objects, so most frameworks accept it with a thin wrapper.
7. Copy the `.tsx` files only if your app uses React. Restyle freely.
   Keep the confirmation dialog for irreversible actions.
8. Delete `react-shim.d.ts` and `jsx.d.ts` once your app types cover them.
   They exist so these templates typecheck on their own with no installs.

## Rules the templates enforce

- Secrets stay server side. The client sends a message and a session id.
- Irreversible tools need a fresh confirmation for that exact call.
- Every tool call writes an audit record with secrets redacted.
- A run stops when it hits the step cap or the cost cap.
- Errors returned to the client never include provider payloads or keys.

Examples use a generic shop and a generic clinic. Change the words to fit
your product. No example assumes a country, currency, or company size.
