import type { HookHandler } from "@openclaw/gateway";

export const handler: HookHandler = async (event) => {
  // Example: react to gateway startup
  if (event.type !== "gateway:startup") return;

  // Add a message or perform setup tasks
  event.messages?.push("Skill factory hook ran on gateway startup.");
};
