export interface CampaignSection {
  heading: string;
  text: string;
}

export interface DemoCampaign {
  demo_id: string;
  brand_label: string;
  campaign_label: string;
  sections: CampaignSection[];
  limitations: string[];
}
