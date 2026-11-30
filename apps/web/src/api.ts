import type { DemoCampaign } from "./types";

const API_BASE_URL = "http://127.0.0.1:8000";

function isDemoCampaign(value: unknown): value is DemoCampaign {
  if (typeof value !== "object" || value === null) {
    return false;
  }

  const candidate = value as Record<string, unknown>;
  return (
    typeof candidate.demo_id === "string" &&
    typeof candidate.brand_label === "string" &&
    typeof candidate.campaign_label === "string" &&
    Array.isArray(candidate.sections) &&
    candidate.sections.every(
      (section: unknown) =>
        typeof section === "object" &&
        section !== null &&
        typeof (section as Record<string, unknown>).heading === "string" &&
        typeof (section as Record<string, unknown>).text === "string",
    ) &&
    Array.isArray(candidate.limitations) &&
    candidate.limitations.every((item: unknown) => typeof item === "string")
  );
}

export async function fetchSyntheticCampaign(): Promise<DemoCampaign> {
  const response = await fetch(`${API_BASE_URL}/api/v1/demo-campaign`);

  let payload: unknown;
  try {
    payload = await response.json();
  } catch {
    throw new Error("The API returned an invalid response.");
  }

  if (!response.ok) {
    throw new Error("The synthetic campaign could not be loaded.");
  }
  if (!isDemoCampaign(payload)) {
    throw new Error(
      "The API response did not match the expected campaign format.",
    );
  }

  return payload;
}
