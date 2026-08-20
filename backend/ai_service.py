import os
import json

class SupplyChainAIService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")

    def query_copilot(self, prompt: str, context: dict = None) -> dict:
        prompt_lower = prompt.lower()

        if "stockout" in prompt_lower or "europe" in prompt_lower or "risk" in prompt_lower:
            return {
                "response": "<strong>Autonomous Risk Assessment:</strong><br/>• <strong>Munich Facility (Critical Risk):</strong> Edge TPU Silicon inventory is at 180 units (Safety Buffer: 350 units). Consumption rate is 20 units/day.<br/>• <strong>Forecast:</strong> Stockout projected in <strong>9 days</strong> unless PO-2026-9921 is authorized.<br/>• <strong>Recommendation:</strong> Authorize PO-2026-9921 ($870,000) to avoid an estimated $4.2M line-down downtime penalty.",
                "confidence": 0.994,
                "suggested_actions": ["Approve PO-2026-9921", "Inspect Munich Inventory", "Schedule Dedicated Air Convoy"]
            }
        elif "yantian" in prompt_lower or "delay" in prompt_lower or "typhoon" in prompt_lower or "port" in prompt_lower:
            return {
                "response": "<strong>Port Congestion Simulation:</strong><br/>• Simulating +4.5 days average dwell time at Yantian.<br/>• Impact: ORD-8942 (500 kWh Batteries) ETA shifts to Oct 28.<br/>• <strong>Autonomous Countermeasure:</strong> Pre-clear US Customs entry manifest via Long Beach green lane to shave 36 hours from landside intermodal transfer.",
                "confidence": 0.962,
                "suggested_actions": ["Pre-clear Manifest", "Reroute Inland Intermodal Rail"]
            }
        elif "supplier" in prompt_lower or "otif" in prompt_lower or "vendor" in prompt_lower:
            return {
                "response": "<strong>Tier-1 Supplier Scorecard Evaluation:</strong><br/>1. <strong>Nippon Carbon Advanced:</strong> 99.8% OTIF, 0.001% defect rate.<br/>2. <strong>Shenzhen TechCorp:</strong> 99.4% OTIF, 0.012% defect rate.<br/>3. <strong>Nordic Packaging:</strong> 98.1% OTIF, 0.005% defect rate.<br/>All 3 vendors qualify for 2027 Autonomous Fast-Track Contract Renewals.",
                "confidence": 0.987,
                "suggested_actions": ["Draft Multi-Year Term Sheet", "Lock-in Volume Discounts"]
            }
        else:
            return {
                "response": f"<strong>AI Telemetry Analysis for '{prompt}':</strong><br/>Our predictive intelligence engine indicates balanced logistics throughput across NA and APAC corridors. Current global OTIF is running at <strong>98.2%</strong> with 0 critical port delays outside Kaohsiung.",
                "confidence": 0.975,
                "suggested_actions": ["View Live Global Map", "Generate Inventory Report"]
            }

ai_service = SupplyChainAIService()
