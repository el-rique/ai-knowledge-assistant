import { apiUrl } from "@/config/api";

export default function Home() {
  return (
    <main>
      <h1>AI Knowledge Assistant</h1>
      <p>Document-grounded answers are coming soon.</p>
      <p className="api-config">API configured at {apiUrl}</p>
    </main>
  );
}

