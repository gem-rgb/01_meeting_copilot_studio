import { loadMeetingSummary } from "./api.js";
import { renderMeetingCopilot } from "./app.js";

function renderLoadingState(root: HTMLElement): void {
  root.textContent = "Loading meeting workspace...";
}

async function bootstrap(): Promise<void> {
  const root = document.getElementById("app");

  if (root === null) {
    throw new Error("Missing #app root element.");
  }

  renderLoadingState(root);
  const summary = await loadMeetingSummary();
  renderMeetingCopilot(root, summary);
}

window.addEventListener("DOMContentLoaded", () => {
  void bootstrap();
});
