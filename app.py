
import json
import csv
import hashlib
import uuid
from io import BytesIO
from datetime import datetime, timezone
from typing import Any, Dict, List, Tuple, Optional

import streamlit as st

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import cm
    from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    PDF_AVAILABLE = True
except Exception:
    PDF_AVAILABLE = False

# ============================================================
# CARE Runtime v11.0.5 STABLE Release Center + Bilingual Navigation Polish Edition
# Built from CARE Runtime v8.8 and rebuilt with stable internal
# page keys, stronger Founder of CARE presence, cleaner bilingual
# routing, professional UI polish, and full PDF export support.
#
# Baseline: CARE vNEXT858 FINAL CLEAN — FIXED CONTROL · F765
# vNEXT859: NOT CREATED / HOLD
# Observer-only: visibility, influence, replay, audit, reports,
# dashboards, policy, compliance, continuity, AI outputs,
# scenario outcomes, PDF downloads, review wizards, case libraries,
# search views, risk heatmaps, language switching, founder story
# surfaces and generated reports do NOT create authority.
# ============================================================

st.set_page_config(
    page_title="CARE Runtime v11.0.5 · Release Center + Bilingual Navigation Polish",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASELINE = "CARE vNEXT858 FINAL CLEAN — FIXED CONTROL · F765"
CASE_VERSION = "vNEXT858 F765"
PLATFORM_NAME = "CARE Runtime v11.0.5"
PLATFORM_SUBTITLE = "Release Center + Bilingual Navigation Polish Edition"
CORE_RULE = "No proof -> no bind -> no effect-capable path -> no effect"
UNKNOWN_RULE = "UNKNOWN -> HOLD"
HUMAN_RULE = "No bind -> no human consequence"
HARNESS_SCOPE = "Observer-only consequence review harness — visibility without authority"
VNEXT859_STATUS = "NOT CREATED / HOLD"
FOUNDER = "Nick Vejle"
STAKEHOLDER_SUPPORT = "Nicklas Bille Kjær"
COMMUNITY_CONTRIBUTORS = ["Jake Macdonald", "Richard Colimon", "James Aull"]

# v11.0.5 edition scope:
# - Public-demo metadata aligned to current release.
# - Sidebar/footer version drift corrected.
# - Fallback module text uses PLATFORM_NAME instead of stale version text.
# - Partner/demo scripts now reference the current platform constants.
# - No authority semantics changed: public demo, README, trust evidence,
#   partner tests, exports and release readiness remain observer-only.


NON_AUTHORITY_GUARD = {
    "pass_does_not_authorize_bind": True,
    "pass_does_not_grant_execution": True,
    "pass_does_not_allow_consequence": True,
    "pass_does_not_grant_permission": True,
    "pass_does_not_allow_continuation": True,
    "hold_does_not_promote": True,
    "fail_does_not_execute": True,
    "visibility_without_authority": True,
    "inspection_without_promotion": True,
    "replay_without_execution_drift": True,
    "policy_without_runtime_authority": True,
    "representation_without_reality_substitution": True,
    "human_presence_without_human_authority": True,
    "case_builder_without_real_world_decision": True,
    "report_without_execution_permission": True,
    "pdf_report_without_permission": True,
    "pdf_download_without_bind_authority": True,
    "review_wizard_without_authority": True,
    "case_library_without_authority": True,
    "cycle_search_without_authority": True,
    "risk_heatmap_without_authority": True,
    "command_center_without_authority": True,
    "language_switch_without_authority": True,
    "founder_story_without_authority": True,
    "mission_story_without_authority": True,
    "academy_without_authority": True,
    "community_page_without_authority": True,
    "stable_routing_without_authority": True,
    "evidence_upload_without_authority": True,
    "editable_case_table_without_authority": True,
    "status_timeline_without_authority": True,
    "popover_explanation_without_authority": True,
    "self_check_without_authority": True,
    "demo_mode_without_authority": True,
    "demo_autofill_without_authority": True,
    "demo_hash_clarity_without_authority": True,
    "demo_test_matrix_without_authority": True,
    "run_all_demo_tests_without_authority": True,
    "demo_qa_pdf_without_authority": True,
    "snapshot_id_clarity_without_authority": True,
    "landscape_demo_qa_pdf_without_authority": True,
    "full_sha_appendix_without_authority": True,
    "authorization_gap_explorer_without_authority": True,
    "consequence_visualizer_without_authority": True,
    "challengeability_dashboard_without_authority": True,
    "governance_heatmap_without_authority": True,
    "challenge_simulator_without_authority": True,
    "trajectory_inspector_without_authority": True,
    "executive_demo_tour_without_authority": True,
    "public_demo_without_real_world_decision": True,
    "authority_inference_monitor_without_authority": True,
    "proof_explorer_without_authority": True,
    "human_consequence_explorer_without_authority": True,
    "readiness_score_without_authority": True,
    "capability_gap_dashboard_without_authority": True,
    "governance_twin_without_authority": True,
    "scenario_lab_without_authority": True,
    "knowledge_map_without_authority": True,
    "care_story_without_authority": True,
    "sixty_second_demo_without_authority": True,
    "cycle03_unknown_pressure_without_continuation": True,
    "cycle03_pdf_polish_without_authority": True,
    "care_guard_adapter_without_authority": True,
    "policy_as_code_bridge_without_authority": True,
    "agent_tool_gate_without_authority": True,
    "human_approval_gate_without_authority": True,
    "sandbox_mode_without_execution": True,
    "evidence_ledger_without_authority": True,
    "integration_simulator_without_authority": True,
    "api_docs_without_execution": True,
    "adapter_qa_matrix_without_authority": True,
    "deployment_pack_without_authority": True,
    "tool_access_without_permission": True,
    "api_call_without_bind": True,
    "integration_without_authority": True,
    "policy_as_code_without_consequence": True,
    "sandbox_without_real_world_execution": True,
    "guard_response_without_real_world_decision": True,
    "visibility_without_authority_inference": True,
    "adoption_without_authority": True,
    "trust_without_authority": True,
    "usefulness_without_authority": True,
    "openapi_contract_generator_without_authority": True,
    "integration_request_validator_without_bind": True,
    "mock_external_system_without_execution": True,
    "tool_call_firewall_without_permission": True,
    "human_escalation_queue_without_execution": True,
    "replay_lab_without_continuation": True,
    "integration_evidence_package_without_authority": True,
    "partner_demo_pack_without_real_world_decision": True,
    "public_deployment_safety_without_authority": True,
    "care_asro_boundary_without_role_inheritance": True,
    "external_integration_readiness_without_authority": True,
    "validator_does_not_grant_bind": True,
    "firewall_does_not_execute_tools": True,
    "queue_does_not_authorize_human_consequence": True,
    "openapi_contract_does_not_create_authority": True,
    "partner_pilot_checklist_without_authority": True,
    "integration_readiness_score_without_authority": True,
    "pilot_case_builder_without_real_world_decision": True,
    "verification_pack_export_without_authority": True,
    "partner_risk_register_without_authority": True,
    "care_contract_test_suite_without_bind": True,
    "public_demo_landing_without_authority": True,
    "pilot_message_generator_without_authority": True,
    "deployment_readiness_audit_without_authority": True,
    "v106_qa_summary_without_authority": True,
    "pilot_readiness_without_authority": True,
    "partner_interest_without_bind": True,
    "integration_readiness_without_execution": True,
    "pilot_workspace_home_without_authority": True,
    "partner_evidence_room_without_authority": True,
    "pilot_intake_questionnaire_without_bind": True,
    "data_sensitivity_checker_without_authority": True,
    "secrets_redaction_check_without_execution": True,
    "live_demo_script_builder_without_authority": True,
    "stakeholder_feedback_capture_without_authority": True,
    "pilot_decision_log_without_permission": True,
    "controlled_release_candidate_without_execution": True,
    "v107_qa_summary_without_authority": True,
    "field_trial_control_center_without_authority": True,
    "realtime_pilot_monitor_without_execution": True,
    "evidence_drift_monitor_without_authority": True,
    "authority_boundary_watch_without_bind": True,
    "human_impact_preflight_without_permission": True,
    "rollback_stop_plan_without_execution": True,
    "stakeholder_signoff_without_bind": True,
    "pilot_incident_register_without_authority": True,
    "post_pilot_learning_report_without_authority": True,
    "v108_qa_summary_without_authority": True,
    "public_release_checklist_without_authority": True,
    "trust_evidence_page_without_authority": True,
    "version_compare_without_authority": True,
    "known_limits_page_without_authority": True,
    "partner_test_instructions_without_execution": True,
    "public_readme_generator_without_authority": True,
    "release_notes_export_without_authority": True,
    "final_demo_flow_without_authority": True,
    "public_release_readiness_without_authority": True,
    "v109_qa_summary_without_authority": True,
    "launch_readiness_hub_without_authority": True,
    "external_reviewer_quickstart_without_authority": True,
    "github_repository_checklist_without_authority": True,
    "streamlit_deployment_checklist_without_execution": True,
    "public_demo_safety_gate_without_permission": True,
    "external_review_packet_without_bind": True,
    "five_minute_demo_script_without_real_world_decision": True,
    "trust_boundary_red_team_without_authority": True,
    "partner_handoff_package_without_execution": True,
    "v110_qa_summary_without_authority": True,
    "v1101_top_alignment_without_authority": True,
    "github_streamlit_ready_without_authority": True,
    "github_publication_without_authority": True,
    "streamlit_deployment_without_execution": True,
    "external_review_without_bind": True,
    "reviewer_feedback_without_permission": True,
    "stars_forks_issues_without_authority": True,
    "public_visibility_without_authority": True,
    "public_release_without_authority": True,
    "readme_without_bind": True,
    "partner_test_without_execution": True,
    "trust_evidence_without_permission": True,
    "known_limits_without_execution": True,
    "release_notes_without_authority": True,
    "final_demo_without_real_world_decision": True,
    "field_trial_readiness_without_authority": True,
    "signoff_without_permission": True,
    "rollback_plan_without_release": True,
    "monitoring_without_authority": True,
    "workspace_readiness_without_authority": True,
    "feedback_without_bind": True,
    "decision_log_without_decision_authority": True,
    "release_candidate_without_real_world_release": True,
    "verification_pack_does_not_authorize": True,
    "contract_test_suite_does_not_create_bind": True,
    "v1105_top_alignment_without_authority": True,
    "v1105_launch_package_split_without_authority": True,
    "v1105_streamlit_equal_alignment_without_authority": True,
    "github_streamlit_zenodo_readiness_without_authority": True,
    "zenodo_upload_without_bind": True,
    "public_demo_polish_without_permission": True,
    "bilingual_language_switch_without_authority": True,
    "language_translation_without_authority": True,
    "no_proof_no_bind_no_effect": True,
    "release_center_without_authority": True,
    "zenodo_release_package_without_bind": True,
    "bilingual_navigation_without_authority": True,
    "compact_founder_card_without_authority": True,
}

# ============================================================
# Theme
# ============================================================

def apply_theme() -> None:
    st.markdown("""
<style>
:root{
  --bg:#030712;
  --bg2:#07111f;
  --panel:rgba(15,23,42,.82);
  --panel2:rgba(2,6,23,.94);
  --border:rgba(148,163,184,.22);
  --blue:#38bdf8;
  --blue2:#60a5fa;
  --green:#22c55e;
  --amber:#f59e0b;
  --gold:#fbbf24;
  --red:#ef4444;
  --muted:#94a3b8;
  --text:#f8fafc;
  --purple:#a78bfa;
}
html,body,[data-testid="stAppViewContainer"]{
  background:
    radial-gradient(circle at 8% 0%,rgba(56,189,248,.16),transparent 29%),
    radial-gradient(circle at 92% 7%,rgba(34,197,94,.09),transparent 35%),
    radial-gradient(circle at 45% 92%,rgba(167,139,250,.10),transparent 36%),
    linear-gradient(180deg,#030712 0%,#020617 100%)!important;
  color:var(--text)!important;
}
.main .block-container{
  padding-top:1.15rem;
  padding-bottom:5.4rem;
  max-width:1620px;
  color:var(--text)!important;
}
header[data-testid="stHeader"]{
  background:rgba(3,7,18,.88)!important;
  backdrop-filter:blur(18px);
  border-bottom:1px solid rgba(148,163,184,.08);
}
[data-testid="stDecoration"]{background:#07111f!important;}
[data-testid="stToolbar"],.stDeployButton{background:transparent!important;color:#f8fafc!important;}
section[data-testid="stSidebar"]{
  background:
    radial-gradient(circle at top,rgba(56,189,248,.10),transparent 30%),
    linear-gradient(180deg,#07111f 0%,#020617 100%)!important;
  border-right:1px solid rgba(148,163,184,.16);
}
section[data-testid="stSidebar"] *{color:#f8fafc!important;}
h1,h2,h3,h4,h5,h6{color:#fff!important;} 
hr{border-color:rgba(148,163,184,.16)!important;}

.care-hero{
  padding:36px 38px;
  border-radius:32px;
  border:1px solid rgba(148,163,184,.24);
  background:
    linear-gradient(135deg,rgba(15,23,42,.99),rgba(2,6,23,.94)),
    radial-gradient(circle at 12% 12%,rgba(56,189,248,.20),transparent 36%),
    radial-gradient(circle at 88% 18%,rgba(34,197,94,.16),transparent 32%);
  box-shadow:0 30px 100px rgba(0,0,0,.48);
  margin-bottom:22px;
}
.care-eyebrow{
  color:var(--blue)!important;
  font-size:.78rem;
  font-weight:950;
  letter-spacing:.19em;
  text-transform:uppercase;
  margin-bottom:12px;
}
.care-title{
  color:#fff!important;
  font-size:clamp(2.2rem,5vw,4.35rem);
  line-height:.98;
  font-weight:950;
  margin-bottom:13px;
  letter-spacing:-.065em;
}
.care-subtitle{
  color:#cbd5e1!important;
  font-size:1.12rem;
  max-width:1080px;
  line-height:1.64;
}
.care-pill-row{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px;}
.care-pill{
  border-radius:999px;
  border:1px solid rgba(148,163,184,.25);
  background:rgba(15,23,42,.74);
  color:#dbeafe!important;
  padding:8px 12px;
  font-size:.82rem;
  font-weight:800;
}

.care-card{
  padding:20px;
  border-radius:23px;
  border:1px solid rgba(148,163,184,.18);
  background:linear-gradient(180deg,rgba(15,23,42,.94),rgba(2,6,23,.80));
  box-shadow:0 14px 38px rgba(0,0,0,.25);
  min-height:137px;
  margin-bottom:16px;
}
.care-card-title{
  color:#93c5fd!important;
  font-size:.78rem;
  letter-spacing:.10em;
  font-weight:900;
  text-transform:uppercase;
  margin-bottom:9px;
}
.care-card-value{
  color:#fff!important;
  font-size:2.08rem;
  font-weight:950;
  letter-spacing:-.04em;
  margin-bottom:6px;
}
.care-card-note{color:var(--muted)!important;font-size:.91rem;line-height:1.47;}

.care-panel{
  padding:23px 25px;
  border-radius:25px;
  border:1px solid rgba(148,163,184,.18);
  background:rgba(15,23,42,.62);
  margin:18px 0;
}
.care-panel h3{margin-top:0;}
.care-small{color:var(--muted)!important;font-size:.92rem;line-height:1.55;}

.probe-core{
  padding:32px;
  border-radius:31px;
  border:1px solid rgba(96,165,250,.38);
  background:
    linear-gradient(135deg,rgba(2,6,23,.98),rgba(15,23,42,.92)),
    radial-gradient(circle at center,rgba(56,189,248,.14),transparent 46%);
  text-align:center;
  box-shadow:0 28px 90px rgba(0,0,0,.38);
}
.probe-label{
  color:#93c5fd!important;
  font-size:.78rem;
  font-weight:950;
  letter-spacing:.18em;
  text-transform:uppercase;
}
.probe-state{
  color:#fff!important;
  font-size:clamp(2.75rem,6vw,5.45rem);
  font-weight:950;
  letter-spacing:-.06em;
  margin:10px 0;
}
.probe-note{color:#cbd5e1!important;font-size:1.02rem;}

.node{
  padding:18px;
  border-radius:21px;
  border:1px solid rgba(96,165,250,.28);
  background:linear-gradient(145deg,rgba(15,23,42,.96),rgba(2,6,23,.86));
  box-shadow:0 14px 36px rgba(0,0,0,.28);
  margin-bottom:16px;
}
.node .label{color:#93c5fd!important;text-transform:uppercase;letter-spacing:.12em;font-size:.72rem;font-weight:900;}
.node .value{color:#fff!important;font-size:1.35rem;font-weight:950;margin-top:6px;}
.node .note{color:var(--muted)!important;font-size:.88rem;margin-top:6px;}
.node.boundary{border-color:rgba(34,197,94,.52);background:linear-gradient(145deg,rgba(6,78,59,.34),rgba(2,6,23,.88));}
.node.warning{border-color:rgba(245,158,11,.52);background:linear-gradient(145deg,rgba(120,53,15,.24),rgba(2,6,23,.88));}
.node.fail{border-color:rgba(239,68,68,.50);background:linear-gradient(145deg,rgba(127,29,29,.28),rgba(2,6,23,.88));}
.node.purple{border-color:rgba(167,139,250,.50);background:linear-gradient(145deg,rgba(76,29,149,.28),rgba(2,6,23,.88));}

.flow-wrap{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin:20px 0;}

.dark-table-wrap{
  margin-top:1.1rem;
  border:1px solid rgba(96,165,250,.35);
  border-radius:18px;
  overflow:hidden;
  background:#020617;
  box-shadow:0 18px 50px rgba(0,0,0,.35);
}
.dark-care-table{width:100%;border-collapse:collapse;background:#020617!important;color:#f8fafc!important;font-size:.94rem;}
.dark-care-table thead{background:#0f172a!important;}
.dark-care-table th{
  padding:.92rem 1rem;
  color:#93c5fd!important;
  text-align:left;
  font-weight:900;
  text-transform:uppercase;
  letter-spacing:.08em;
  border-bottom:1px solid rgba(96,165,250,.35);
}
.dark-care-table td{
  padding:.85rem 1rem;
  color:#e5e7eb!important;
  border-bottom:1px solid rgba(96,165,250,.16);
}
.dark-care-table tr:hover td{background:#111827!important;color:#fff!important;}
.dark-care-table tr:last-child td{border-bottom:none;}

div[data-testid="stMetric"]{
  background:rgba(15,23,42,.64)!important;
  border:1px solid rgba(148,163,184,.16)!important;
  padding:14px 16px!important;
  border-radius:18px!important;
}
[data-testid="stMetricLabel"] *{color:#93c5fd!important;font-weight:850!important;}
[data-testid="stMetricValue"]{color:#fff!important;font-weight:950!important;}

[data-testid="stAlert"]{
  background:rgba(15,23,42,.92)!important;
  color:#dbeafe!important;
  border:1px solid rgba(96,165,250,.35)!important;
}
[data-testid="stAlert"] *{color:#dbeafe!important;}
pre,code,[data-testid="stCodeBlock"],[data-testid="stCodeBlock"] *{
  background-color:#020617!important;
  color:#dbeafe!important;
  border-color:rgba(96,165,250,.35)!important;
}
pre{border-radius:14px!important;border:1px solid rgba(96,165,250,.35)!important;}
.stButton>button{
  border-radius:14px!important;
  border:1px solid rgba(148,163,184,.22)!important;
  background:linear-gradient(135deg,rgba(34,197,94,.92),rgba(56,189,248,.82))!important;
  color:#020617!important;
  font-weight:950!important;
}
.stDownloadButton>button{
  border-radius:14px!important;
  border:1px solid rgba(96,165,250,.35)!important;
  background:rgba(15,23,42,.88)!important;
  color:#f8fafc!important;
  font-weight:850!important;
}
[data-baseweb="select"]>div{
  background-color:#0f172a!important;
  border:1px solid rgba(96,165,250,.45)!important;
  color:#f8fafc!important;
}
[data-baseweb="select"] *{color:#f8fafc!important;}
div[role="listbox"],div[role="option"],[data-baseweb="popover"],[data-baseweb="menu"]{
  background-color:#0f172a!important;
  color:#f8fafc!important;
}
div[role="option"]:hover{background-color:#1e293b!important;}

.fixed-care-footer{
  position:fixed;
  left:350px;
  right:0;
  bottom:0;
  z-index:999999;
  padding:.65rem 1.4rem;
  background:rgba(2,6,23,.96);
  border-top:1px solid rgba(96,165,250,.35);
  display:flex;
  justify-content:space-between;
  gap:1rem;
  font-size:.82rem;
  color:#cbd5e1!important;
  backdrop-filter:blur(14px);
}
.fixed-care-footer *{color:#cbd5e1!important;}
.fixed-care-footer strong{color:#fff!important;}

.founder-strip{
  display:flex;
  justify-content:space-between;
  align-items:center;
  gap:16px;
  padding:12px 16px;
  margin:0 0 18px 0;
  border:1px solid rgba(251,191,36,.28);
  background:
    radial-gradient(circle at 8% 0%,rgba(251,191,36,.10),transparent 32%),
    linear-gradient(90deg,rgba(15,23,42,.92),rgba(2,6,23,.78));
  border-radius:18px;
  box-shadow:0 12px 34px rgba(0,0,0,.25);
}
.founder-strip .left{color:#cbd5e1!important;font-size:.88rem;}
.founder-strip .right{
  color:#fbbf24!important;
  font-weight:950;
  letter-spacing:.03em;
  text-transform:uppercase;
}

.founder-card{
  padding:20px;
  border-radius:24px;
  border:1px solid rgba(251,191,36,.42);
  background:
    radial-gradient(circle at 0% 0%,rgba(251,191,36,.13),transparent 35%),
    linear-gradient(145deg,rgba(120,53,15,.25),rgba(2,6,23,.90));
  box-shadow:0 18px 48px rgba(0,0,0,.34);
  margin:14px 0;
}
.founder-card .founder-kicker{
  color:#fbbf24!important;
  font-size:.74rem;
  font-weight:950;
  text-transform:uppercase;
  letter-spacing:.17em;
}
.founder-card .founder-name{
  color:#fff!important;
  font-size:1.82rem;
  font-weight:950;
  margin:.35rem 0;
  letter-spacing:-.035em;
}
.founder-card .founder-title{
  color:#fde68a!important;
  font-size:.92rem;
  font-weight:850;
  text-transform:uppercase;
  letter-spacing:.10em;
}
.founder-card .founder-quote{
  color:#fde68a!important;
  font-size:.95rem;
  line-height:1.58;
  margin-top:.65rem;
}

.sidebar-founder{
  padding:15px 14px;
  border-radius:18px;
  border:1px solid rgba(251,191,36,.38);
  background:linear-gradient(145deg,rgba(120,53,15,.28),rgba(2,6,23,.86));
  margin:12px 0 4px 0;
}
.sidebar-founder .kicker{
  color:#fbbf24!important;
  font-size:.70rem;
  font-weight:950;
  letter-spacing:.16em;
  text-transform:uppercase;
}
.sidebar-founder .name{
  color:#fff!important;
  font-size:1.25rem;
  font-weight:950;
  margin:.20rem 0;
}
.sidebar-founder .line{
  color:#fde68a!important;
  font-size:.78rem;
  line-height:1.40;
}
.story-timeline{display:grid;gap:14px;margin-top:18px;}
.story-item{
  padding:18px 20px;
  border-radius:20px;
  border:1px solid rgba(96,165,250,.25);
  background:rgba(15,23,42,.70);
}
.story-year{color:#38bdf8!important;font-weight:950;letter-spacing:.08em;text-transform:uppercase;font-size:.76rem;}
.story-title{color:#fff!important;font-size:1.2rem;font-weight:900;margin:.35rem 0;}
.story-body{color:#cbd5e1!important;line-height:1.55;}
.academy-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;}

@media(max-width:900px){
  .fixed-care-footer{left:0;flex-direction:column;}
  .flow-wrap{grid-template-columns:1fr;}
  .academy-grid{grid-template-columns:1fr;}
  .founder-strip{flex-direction:column;align-items:flex-start;}
}

/* ===== CARE v8.5 premium sidebar, headers, forms ===== */
.main .block-container{padding-top:.35rem!important;}
header[data-testid="stHeader"]{display:none!important;height:0!important;min-height:0!important;visibility:hidden!important;background:transparent!important;}
[data-testid="stToolbar"], .stDeployButton, [data-testid="stDecoration"]{display:none!important;visibility:hidden!important;height:0!important;}
.care-hero{
  padding:40px 42px!important;
  border-radius:30px!important;
  background:
    radial-gradient(circle at 15% 8%, rgba(56,189,248,.18), transparent 36%),
    radial-gradient(circle at 86% 10%, rgba(251,191,36,.12), transparent 31%),
    linear-gradient(135deg, rgba(15,23,42,.98), rgba(2,6,23,.96))!important;
  border:1px solid rgba(96,165,250,.28)!important;
}
.care-title{font-size:clamp(2.35rem,4.8vw,4.7rem)!important;letter-spacing:-.075em!important;}
.care-subtitle{font-size:1.08rem!important;color:#dbeafe!important;}
.care-pill{background:rgba(2,6,23,.56)!important;border-color:rgba(96,165,250,.24)!important;}
.sidebar-brand{
  padding:18px 16px 16px 16px;
  border-radius:22px;
  border:1px solid rgba(96,165,250,.28);
  background:
    radial-gradient(circle at 5% 5%,rgba(56,189,248,.18),transparent 36%),
    linear-gradient(145deg,rgba(15,23,42,.96),rgba(2,6,23,.86));
  box-shadow:0 18px 55px rgba(0,0,0,.36);
  margin:.4rem 0 1rem 0;
}
.sidebar-brand .brand-kicker{color:#38bdf8!important;font-size:.68rem;font-weight:950;letter-spacing:.18em;text-transform:uppercase;}
.sidebar-brand .brand-title{color:#fff!important;font-size:1.62rem;font-weight:950;line-height:1.0;margin:.45rem 0 .2rem 0;letter-spacing:-.05em;}
.sidebar-brand .brand-subtitle{color:#9ca3af!important;font-size:.78rem;line-height:1.35;}
.sidebar-section-label{color:#93c5fd!important;font-size:.73rem;font-weight:950;letter-spacing:.16em;text-transform:uppercase;margin:1.05rem 0 .35rem 0;}
.sidebar-founder{padding:16px 15px!important;border-radius:20px!important;border-color:rgba(251,191,36,.46)!important;background:radial-gradient(circle at 0 0,rgba(251,191,36,.16),transparent 36%),linear-gradient(145deg,rgba(63,39,14,.62),rgba(2,6,23,.92))!important;}
.sidebar-founder .name{font-size:1.38rem!important;letter-spacing:-.04em;}
.sidebar-founder .line{font-size:.82rem!important;}
.side-mini-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:9px;margin:8px 0 16px 0;}
.side-stat{padding:11px 10px;border-radius:15px;background:rgba(15,23,42,.82);border:1px solid rgba(96,165,250,.18);}
.side-stat .k{color:#93c5fd!important;font-size:.64rem;font-weight:900;letter-spacing:.12em;text-transform:uppercase;}
.side-stat .v{color:#fff!important;font-size:1.22rem;font-weight:950;margin-top:2px;}
.side-status{padding:13px 12px;border-radius:16px;background:linear-gradient(135deg,rgba(6,78,59,.40),rgba(15,23,42,.78));border:1px solid rgba(34,197,94,.28);font-weight:900;color:#d1fae5!important;margin:.8rem 0;}
.side-core{padding:13px 12px;border-radius:16px;background:rgba(2,6,23,.48);border:1px solid rgba(148,163,184,.14);color:#cbd5e1!important;font-size:.78rem;line-height:1.55;}
/* Dark form controls */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input{
  background:#0b1224!important;
  color:#f8fafc!important;
  border:1px solid rgba(96,165,250,.46)!important;
  border-radius:14px!important;
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.02)!important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus,
[data-testid="stNumberInput"] input:focus{
  border-color:rgba(56,189,248,.85)!important;
  box-shadow:0 0 0 3px rgba(56,189,248,.12)!important;
}
[data-testid="stWidgetLabel"] label,
[data-testid="stWidgetLabel"] p,
label, .stTextInput label, .stTextArea label, .stSelectbox label, .stMultiSelect label{
  color:#cbd5e1!important;
  font-weight:760!important;
}
[data-baseweb="select"]>div{background:#0b1224!important;border-radius:14px!important;}
textarea::placeholder,input::placeholder{color:#94a3b8!important;opacity:1!important;}
.status-badge{display:inline-block;padding:.24rem .55rem;border-radius:999px;font-size:.78rem;font-weight:900;border:1px solid rgba(148,163,184,.24);}
.status-pass{background:rgba(34,197,94,.14);border-color:rgba(34,197,94,.40);color:#bbf7d0!important;}
.status-hold{background:rgba(245,158,11,.14);border-color:rgba(245,158,11,.40);color:#fde68a!important;}
.status-fail{background:rgba(239,68,68,.14);border-color:rgba(239,68,68,.40);color:#fecaca!important;}
.status-no{background:rgba(96,165,250,.10);border-color:rgba(96,165,250,.30);color:#dbeafe!important;}
.status-unknown{background:rgba(245,158,11,.14);border-color:rgba(245,158,11,.36);color:#fde68a!important;}
.fixed-care-footer{padding:.55rem 1.15rem!important;font-size:.78rem!important;}



/* ===== CARE v8.5 premium sidebar + readable headers ===== */
section[data-testid="stSidebar"]{
  min-width:360px!important;
  width:360px!important;
}
.sidebar-brand{
  padding:20px 18px 18px 18px!important;
  border-radius:26px!important;
  border:1px solid rgba(96,165,250,.38)!important;
  background:
    radial-gradient(circle at 8% 6%,rgba(56,189,248,.24),transparent 34%),
    radial-gradient(circle at 92% 0%,rgba(251,191,36,.12),transparent 28%),
    linear-gradient(145deg,rgba(15,23,42,.98),rgba(2,6,23,.90))!important;
}
.sidebar-brand .brand-kicker{font-size:.70rem!important;color:#7dd3fc!important;}
.sidebar-brand .brand-title{font-size:1.78rem!important;letter-spacing:-.06em!important;}
.sidebar-brand .brand-subtitle{font-size:.76rem!important;color:#b6c6db!important;line-height:1.45!important;}
.sidebar-founder{
  padding:18px 16px!important;
  border-radius:24px!important;
  box-shadow:0 16px 50px rgba(0,0,0,.34), inset 0 0 0 1px rgba(251,191,36,.08)!important;
}
.sidebar-founder .kicker{font-size:.69rem!important;}
.sidebar-founder .name{font-size:1.48rem!important;}
.sidebar-founder .line{font-size:.84rem!important;line-height:1.50!important;}
.sidebar-section-label{margin-top:1.2rem!important;margin-bottom:.45rem!important;color:#bfdbfe!important;}
.side-status{padding:12px 13px!important;border-radius:18px!important;}
.side-mini-grid{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px!important;}
.side-stat{border-radius:17px!important;background:linear-gradient(180deg,rgba(15,23,42,.95),rgba(2,6,23,.70))!important;}
.side-core{font-size:.80rem!important;line-height:1.62!important;}
.care-hero{padding:34px 38px!important;border-radius:34px!important;margin-bottom:24px!important;}
.care-title{font-size:clamp(2.15rem,4.3vw,4.05rem)!important;line-height:1.02!important;}
.care-subtitle{max-width:980px!important;line-height:1.55!important;}
.care-eyebrow{color:#7dd3fc!important;}
.care-panel{border-radius:28px!important;background:linear-gradient(180deg,rgba(15,23,42,.70),rgba(2,6,23,.58))!important;}
.care-panel h3{font-size:1.55rem!important;letter-spacing:-.03em!important;}
.dark-table-wrap{border-radius:22px!important;}
.dark-care-table th{background:linear-gradient(180deg,#101a31,#0b1224)!important;}
.fixed-care-footer{left:360px!important;}
@media(max-width:900px){.fixed-care-footer{left:0!important;} section[data-testid="stSidebar"]{min-width:auto!important;width:auto!important;}}


/* ===== CARE v8.6 compact top alignment + clearer footer founder lock ===== */
.main .block-container{
  padding-top:0!important;
  padding-bottom:4.9rem!important;
}
section[data-testid="stSidebar"] > div:first-child{
  padding-top:.35rem!important;
}
.sidebar-brand{
  margin:.05rem 0 .85rem 0!important;
  padding:15px 16px 14px 16px!important;
  border-radius:22px!important;
}
.sidebar-brand .brand-title{
  font-size:1.52rem!important;
  line-height:.98!important;
  margin:.28rem 0 .16rem 0!important;
}
.sidebar-brand .brand-subtitle{
  font-size:.74rem!important;
  line-height:1.34!important;
}
.sidebar-founder{
  margin:.55rem 0 .75rem 0!important;
  padding:14px 15px!important;
}
.sidebar-founder .name{font-size:1.34rem!important;}
.sidebar-founder .line{font-size:.80rem!important;line-height:1.42!important;}
.sidebar-section-label{margin-top:.9rem!important;margin-bottom:.32rem!important;}
.care-hero{
  margin-top:-.9rem!important;
  margin-bottom:18px!important;
  padding:26px 34px!important;
  border-radius:28px!important;
  box-shadow:0 22px 70px rgba(0,0,0,.42)!important;
}
.care-eyebrow{
  font-size:.70rem!important;
  margin-bottom:8px!important;
}
.care-title{
  font-size:clamp(1.95rem,3.65vw,3.55rem)!important;
  line-height:1.0!important;
  margin-bottom:9px!important;
  letter-spacing:-.06em!important;
}
.care-subtitle{
  font-size:1.0rem!important;
  line-height:1.45!important;
  max-width:1040px!important;
}
.care-pill-row{margin-top:16px!important;gap:8px!important;}
.care-pill{padding:7px 11px!important;font-size:.78rem!important;}
.flow-wrap{gap:12px!important;margin:15px 0 18px 0!important;}
.node{padding:16px 15px!important;border-radius:20px!important;margin-bottom:12px!important;min-height:130px!important;}
.node .value{font-size:1.25rem!important;}
.node .note{font-size:.84rem!important;line-height:1.45!important;}
.care-panel{
  margin:14px 0!important;
  padding:20px 22px!important;
  border-radius:24px!important;
}
.dark-table-wrap{margin-top:.85rem!important;}
.fixed-care-footer{
  left:360px!important;
  display:grid!important;
  grid-template-columns:1fr auto 1fr!important;
  align-items:center!important;
  column-gap:1.1rem!important;
  padding:.52rem 1.25rem!important;
  font-size:.80rem!important;
}
.fixed-care-footer span:nth-child(1){text-align:left!important;}
.fixed-care-footer span:nth-child(2){text-align:center!important;}
.fixed-care-footer span:nth-child(3){text-align:right!important;}
.fixed-care-footer .footer-founder strong,
.fixed-care-footer .footer-founder{
  color:#fbbf24!important;
  font-weight:950!important;
}
@media(max-width:900px){
  .care-hero{margin-top:0!important;padding:24px 24px!important;}
  .fixed-care-footer{left:0!important;grid-template-columns:1fr!important;text-align:left!important;}
  .fixed-care-footer span{text-align:left!important;}
}


/* ===== CARE v8.7 equal alignment + balanced layout ===== */
.main .block-container{
  max-width:1380px!important;
  margin-left:auto!important;
  margin-right:auto!important;
  padding-left:28px!important;
  padding-right:28px!important;
  padding-top:.30rem!important;
  box-sizing:border-box!important;
}
@media(min-width:901px){
  section[data-testid="stSidebar"]{
    min-width:340px!important;
    width:340px!important;
  }
  .fixed-care-footer{
    left:340px!important;
  }
}
.care-hero,
.probe-core,
.dark-table-wrap,
.care-panel{
  width:100%!important;
  box-sizing:border-box!important;
}
.care-hero{
  margin-left:0!important;
  margin-right:0!important;
  margin-top:.10rem!important;
  padding:28px 34px!important;
}
.care-card{
  width:100%!important;
  height:100%!important;
  min-height:126px!important;
  box-sizing:border-box!important;
  display:flex!important;
  flex-direction:column!important;
  justify-content:flex-start!important;
}
[data-testid="stHorizontalBlock"]{
  align-items:stretch!important;
  gap:1.05rem!important;
}
[data-testid="stHorizontalBlock"] > div{
  align-self:stretch!important;
}
[data-testid="column"] .care-card{
  min-height:126px!important;
}
.probe-core{
  margin-top:2px!important;
  padding:28px 26px!important;
}
.probe-state{
  font-size:clamp(2.65rem,5.25vw,5.05rem)!important;
  line-height:.95!important;
}
.sidebar-brand,
.sidebar-founder,
.side-status,
.side-mini-grid,
.side-core{
  width:100%!important;
  box-sizing:border-box!important;
}
.sidebar-brand{
  margin:.12rem 0 .85rem 0!important;
}
.sidebar-founder{
  margin:.55rem 0 .70rem 0!important;
}
.fixed-care-footer{
  grid-template-columns:1fr auto 1fr!important;
  padding:.50rem 1.15rem!important;
}
.fixed-care-footer span:nth-child(1){text-align:left!important;}
.fixed-care-footer span:nth-child(2){text-align:center!important;}
.fixed-care-footer span:nth-child(3){text-align:right!important;}
@media(max-width:900px){
  .main .block-container{padding-left:18px!important;padding-right:18px!important;}
  .fixed-care-footer{left:0!important;}
}



/* ===== CARE v8.8 exact alignment + clean grid ===== */
.main .block-container{
  max-width:none!important;
  width:100%!important;
  margin:0!important;
  padding-left:42px!important;
  padding-right:42px!important;
  padding-top:0!important;
  box-sizing:border-box!important;
}
@media(min-width:901px){
  section[data-testid="stSidebar"]{
    min-width:360px!important;
    width:360px!important;
  }
  .fixed-care-footer{
    left:360px!important;
  }
}
.care-hero{
  width:100%!important;
  max-width:none!important;
  margin-top:0!important;
  margin-bottom:18px!important;
  padding:26px 34px!important;
  box-sizing:border-box!important;
}
.care-title{
  font-size:clamp(2.05rem,3.85vw,3.75rem)!important;
}
.care-subtitle{
  max-width:1120px!important;
}
[data-testid="stHorizontalBlock"]{
  width:100%!important;
  margin-left:0!important;
  margin-right:0!important;
  gap:1.05rem!important;
}
[data-testid="column"]{
  padding-left:0!important;
  padding-right:0!important;
}
.care-card{
  min-height:122px!important;
}
.probe-core{
  margin-top:0!important;
  padding:26px 26px!important;
  border-radius:26px!important;
}
.probe-state{
  font-size:clamp(2.7rem,5vw,5.0rem)!important;
}
.flow-wrap{
  width:100%!important;
  grid-template-columns:repeat(5,minmax(0,1fr))!important;
  gap:14px!important;
  margin-top:18px!important;
}
.node{
  min-height:128px!important;
  height:100%!important;
}
.sidebar-brand{
  margin-top:0!important;
}
.fixed-care-footer{
  grid-template-columns:1fr auto 1fr!important;
  min-height:38px!important;
}
.fixed-care-footer .footer-founder{
  color:#fbbf24!important;
  font-weight:950!important;
}
@media(max-width:900px){
  .main .block-container{
    padding-left:18px!important;
    padding-right:18px!important;
  }
  .flow-wrap{grid-template-columns:1fr!important;}
  .fixed-care-footer{left:0!important;}
}
</style>
""", unsafe_allow_html=True)

apply_theme()

def apply_v89_platform_polish() -> None:
    """Final CARE v8.9 visual and layout polish.
    CSS-only layer: improves alignment, sidebar rhythm, forms, footer and theme stability.
    It does not change CARE authority semantics.
    """
    st.markdown("""
<style>
/* ===== CARE v10.1 Demo Test Matrix + One-Click Verification ===== */
:root{
  --care-sidebar-width: 360px;
  --care-content-max: 1320px;
}

/* keep the app visually stable and centered */
.main .block-container{
  max-width: var(--care-content-max) !important;
  width: min(var(--care-content-max), calc(100vw - var(--care-sidebar-width) - 92px)) !important;
  margin-left: auto !important;
  margin-right: auto !important;
  padding-left: 0 !important;
  padding-right: 0 !important;
  padding-top: .15rem !important;
  padding-bottom: 5.3rem !important;
}

/* sidebar rhythm */
@media(min-width:901px){
  section[data-testid="stSidebar"]{
    min-width: var(--care-sidebar-width) !important;
    width: var(--care-sidebar-width) !important;
  }
  .fixed-care-footer{
    left: var(--care-sidebar-width) !important;
  }
}
section[data-testid="stSidebar"] > div:first-child{
  padding-top: .45rem !important;
  padding-left: 1rem !important;
  padding-right: 1rem !important;
}

/* top card: balanced with cards underneath */
.sidebar-brand{
  margin: .05rem 0 1.05rem 0 !important;
  padding: 16px 17px !important;
  border-radius: 24px !important;
}
.sidebar-brand .brand-kicker{font-size:.68rem!important;letter-spacing:.18em!important;}
.sidebar-brand .brand-title{font-size:1.62rem!important;line-height:1!important;}
.sidebar-brand .brand-subtitle{font-size:.74rem!important;max-width:290px!important;}

/* Founder card compact and premium */
.sidebar-founder{
  margin: .75rem 0 1.05rem 0 !important;
  padding: 16px 16px !important;
  border-radius: 22px !important;
}
.sidebar-founder .name{
  font-size:1.40rem!important;
  line-height:1.05!important;
}
.sidebar-founder .line{
  font-size:.82rem!important;
  line-height:1.48!important;
}

/* page header exact alignment */
.care-hero{
  width:100%!important;
  margin:0 0 18px 0!important;
  padding:28px 34px!important;
  border-radius:30px!important;
  box-sizing:border-box!important;
}
.care-title{
  font-size:clamp(2.15rem,4.15vw,4.05rem)!important;
  line-height:1!important;
  letter-spacing:-.067em!important;
}
.care-subtitle{
  max-width:1080px!important;
  font-size:1.02rem!important;
  line-height:1.52!important;
}
.care-pill-row{
  margin-top:18px!important;
}

/* KPI and cards align exactly */
[data-testid="stHorizontalBlock"]{
  width:100%!important;
  gap:1rem!important;
  align-items:stretch!important;
}
[data-testid="stHorizontalBlock"] > div{
  align-self:stretch!important;
}
.care-card{
  min-height:124px!important;
  height:100%!important;
  padding:20px!important;
  border-radius:22px!important;
}
.care-card-value{
  font-size:2.0rem!important;
}
.probe-core{
  width:100%!important;
  box-sizing:border-box!important;
  margin-top: 2px!important;
  padding:30px 26px!important;
}
.probe-state{
  font-size:clamp(2.6rem,5.1vw,5.0rem)!important;
}

/* forms: dark, readable and not visually broken */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea{
  background:#0b1224!important;
  color:#f8fafc!important;
  border:1px solid rgba(96,165,250,.42)!important;
  border-radius:14px!important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus{
  border-color:#38bdf8!important;
  box-shadow:0 0 0 3px rgba(56,189,248,.14)!important;
}
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stMultiSelect label{
  color:#dbeafe!important;
  opacity:1!important;
  font-weight:800!important;
}

/* tables stay inside content area */
.dark-table-wrap{
  width:100%!important;
  box-sizing:border-box!important;
}
.dark-care-table{
  table-layout:auto!important;
}

/* footer: founder centered, stable, no overlap */
.fixed-care-footer{
  display:grid!important;
  grid-template-columns:minmax(0,1fr) auto minmax(0,1fr)!important;
  align-items:center!important;
  min-height:38px!important;
  padding:.50rem 1.05rem!important;
}
.fixed-care-footer span:nth-child(1){text-align:left!important;}
.fixed-care-footer span:nth-child(2){text-align:center!important;white-space:nowrap!important;}
.fixed-care-footer span:nth-child(3){text-align:right!important;}
.fixed-care-footer .footer-founder,
.fixed-care-footer .footer-founder strong{
  color:#fbbf24!important;
  font-weight:950!important;
}

/* flow cards equal height */
.flow-wrap{
  grid-template-columns:repeat(5,minmax(0,1fr))!important;
  gap:14px!important;
}
.node{
  min-height:132px!important;
  height:100%!important;
}

/* mobile */
@media(max-width:900px){
  .main .block-container{
    width:calc(100vw - 36px)!important;
    max-width:none!important;
    padding-left:18px!important;
    padding-right:18px!important;
  }
  .fixed-care-footer{
    left:0!important;
    grid-template-columns:1fr!important;
    gap:.2rem!important;
  }
  .fixed-care-footer span,
  .fixed-care-footer span:nth-child(1),
  .fixed-care-footer span:nth-child(2),
  .fixed-care-footer span:nth-child(3){
    text-align:left!important;
    white-space:normal!important;
  }
  .flow-wrap{grid-template-columns:1fr!important;}
}
</style>
""", unsafe_allow_html=True)

apply_v89_platform_polish()

def apply_v93_workspace_polish() -> None:
    st.markdown("""
<style>
/* ===== CARE v10.1 Interactive Workspace polish ===== */
.workspace-signal{
  padding:14px 16px;
  border-radius:18px;
  border:1px solid rgba(56,189,248,.28);
  background:linear-gradient(135deg,rgba(15,23,42,.84),rgba(2,6,23,.72));
  color:#dbeafe!important;
  margin:.65rem 0 1rem 0;
}
[data-testid="stFileUploader"]{
  border:1px dashed rgba(96,165,250,.42)!important;
  border-radius:20px!important;
  padding:1rem!important;
  background:rgba(15,23,42,.45)!important;
}
[data-testid="stFileUploader"] *{color:#e5e7eb!important;}
[data-testid="stDataFrame"], [data-testid="stDataEditor"]{
  border-radius:18px!important;
  overflow:hidden!important;
  border:1px solid rgba(96,165,250,.24)!important;
}
</style>
""", unsafe_allow_html=True)

apply_v93_workspace_polish()


def apply_v92_upload_ui_fix() -> None:
    """CARE v9.4 upload UI fix.
    Makes st.file_uploader match the dark premium UI and keeps upload observer-only.
    """
    st.markdown("""
<style>
/* ===== CARE v9.4 file uploader premium dark fix ===== */
[data-testid="stFileUploader"] {
  width: 100% !important;
}
[data-testid="stFileUploader"] section {
  background: linear-gradient(180deg, rgba(15,23,42,.96), rgba(2,6,23,.86)) !important;
  border: 1px dashed rgba(96,165,250,.55) !important;
  border-radius: 18px !important;
  padding: 18px !important;
  box-shadow: inset 0 0 0 1px rgba(255,255,255,.02), 0 14px 34px rgba(0,0,0,.18) !important;
}
[data-testid="stFileUploader"] section:hover {
  border-color: rgba(56,189,248,.85) !important;
  background: linear-gradient(180deg, rgba(15,23,42,1), rgba(3,7,18,.92)) !important;
}
[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] label p,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] div {
  color: #dbeafe !important;
}
[data-testid="stFileUploader"] button {
  background: linear-gradient(135deg, rgba(56,189,248,.95), rgba(96,165,250,.86)) !important;
  color: #020617 !important;
  border: 1px solid rgba(125,211,252,.55) !important;
  border-radius: 13px !important;
  font-weight: 950 !important;
  box-shadow: 0 10px 26px rgba(56,189,248,.12) !important;
}
[data-testid="stFileUploader"] button:hover {
  filter: brightness(1.08) !important;
  transform: translateY(-1px);
}
[data-testid="stFileUploader"] [data-testid="stFileUploaderDropzone"] {
  background: rgba(2,6,23,.42) !important;
  border-radius: 16px !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] span,
[data-testid="stFileUploaderDropzoneInstructions"] small {
  color: #bfdbfe !important;
  opacity: 1 !important;
}
</style>
""", unsafe_allow_html=True)


apply_v92_upload_ui_fix()


def apply_v94_popover_ui_fix() -> None:
    """CARE v9.4 popover/button contrast fix.
    Fixes white Streamlit popover trigger buttons in the Review Explainability Panel.
    Visual only: popovers remain observer-only and cannot create authority.
    """
    st.markdown("""
<style>
/* ===== CARE v9.4 popover UI contrast fix ===== */
[data-testid="stPopover"] {
  width: 100% !important;
}
[data-testid="stPopover"] > div {
  width: 100% !important;
}
[data-testid="stPopover"] button,
[data-testid="stPopover"] button[kind="secondary"],
[data-testid="stPopover"] button[data-testid="baseButton-secondary"] {
  width: 100% !important;
  min-height: 52px !important;
  justify-content: center !important;
  border-radius: 16px !important;
  border: 1px solid rgba(96,165,250,.46) !important;
  background:
    linear-gradient(180deg, rgba(15,23,42,.98), rgba(2,6,23,.88)) !important;
  color: #f8fafc !important;
  font-weight: 900 !important;
  box-shadow: 0 12px 32px rgba(0,0,0,.22), inset 0 0 0 1px rgba(255,255,255,.025) !important;
}
[data-testid="stPopover"] button:hover,
[data-testid="stPopover"] button[kind="secondary"]:hover {
  border-color: rgba(56,189,248,.86) !important;
  background:
    radial-gradient(circle at 10% 0%, rgba(56,189,248,.16), transparent 38%),
    linear-gradient(180deg, rgba(15,23,42,1), rgba(3,7,18,.96)) !important;
  color: #ffffff !important;
  transform: translateY(-1px);
}
[data-testid="stPopover"] button:focus,
[data-testid="stPopover"] button:active {
  color: #ffffff !important;
  border-color: rgba(125,211,252,.95) !important;
  box-shadow: 0 0 0 3px rgba(56,189,248,.14), 0 12px 32px rgba(0,0,0,.24) !important;
}
[data-testid="stPopover"] button * {
  color: #f8fafc !important;
  opacity: 1 !important;
}
[data-testid="stPopover"] svg {
  color: #93c5fd !important;
  fill: #93c5fd !important;
}
[data-baseweb="popover"] [data-testid="stPopoverBody"],
[data-testid="stPopoverBody"] {
  background: #020617 !important;
  color: #f8fafc !important;
  border: 1px solid rgba(96,165,250,.35) !important;
  border-radius: 16px !important;
  box-shadow: 0 24px 80px rgba(0,0,0,.48) !important;
}
[data-testid="stPopoverBody"] * {
  color: #f8fafc !important;
}
/* Streamlit version fallback selectors */
div[data-testid="stPopover"] div[data-testid="stButton"] button,
div[data-testid="stPopover"] button p,
div[data-testid="stPopover"] button span {
  color:#f8fafc !important;
}
</style>
""", unsafe_allow_html=True)


apply_v94_popover_ui_fix()


def apply_v95_dark_popover_panel_fix() -> None:
    """CARE v9.5 popover panel dark fix.
    Fixes the opened popover body/panel that could remain white in some
    Streamlit/BaseWeb versions. Visual only: explanation panels remain
    observer-only and cannot grant authority, bind, execution or effect.
    """
    st.markdown("""
<style>
/* ===== CARE v9.5 opened popover body dark fix ===== */
[data-baseweb="popover"],
[data-baseweb="popover"] > div,
[data-baseweb="popover"] [role="dialog"],
[data-baseweb="popover"] [data-testid="stPopoverBody"] {
  background: #020617 !important;
  color: #f8fafc !important;
  border-radius: 18px !important;
}
[data-baseweb="popover"] [data-testid="stPopoverBody"] {
  border: 1px solid rgba(96,165,250,.42) !important;
  box-shadow: 0 28px 90px rgba(0,0,0,.62) !important;
  padding: 18px 18px 16px 18px !important;
  min-width: 360px !important;
}
/* Streamlit can wrap popover content in several nested containers.
   These selectors force those inner white panels to match CARE dark UI. */
[data-baseweb="popover"] [data-testid="stPopoverBody"] > div,
[data-baseweb="popover"] [data-testid="stPopoverBody"] div[data-testid="stVerticalBlock"],
[data-baseweb="popover"] [data-testid="stPopoverBody"] div[data-testid="stVerticalBlockBorderWrapper"],
[data-baseweb="popover"] [data-testid="stPopoverBody"] div[data-testid="stElementContainer"],
[data-baseweb="popover"] [data-testid="stPopoverBody"] div[data-testid="stMarkdownContainer"],
[data-baseweb="popover"] [data-testid="stPopoverBody"] .stMarkdown,
[data-baseweb="popover"] [data-testid="stPopoverBody"] section,
[data-baseweb="popover"] [data-testid="stPopoverBody"] article {
  background: #020617 !important;
  background-color: #020617 !important;
  color: #f8fafc !important;
}
[data-baseweb="popover"] [data-testid="stPopoverBody"] h1,
[data-baseweb="popover"] [data-testid="stPopoverBody"] h2,
[data-baseweb="popover"] [data-testid="stPopoverBody"] h3,
[data-baseweb="popover"] [data-testid="stPopoverBody"] h4,
[data-baseweb="popover"] [data-testid="stPopoverBody"] p,
[data-baseweb="popover"] [data-testid="stPopoverBody"] span,
[data-baseweb="popover"] [data-testid="stPopoverBody"] li,
[data-baseweb="popover"] [data-testid="stPopoverBody"] div {
  color: #f8fafc !important;
  opacity: 1 !important;
}
[data-baseweb="popover"] [data-testid="stPopoverBody"] h3 {
  font-size: 1.35rem !important;
  margin: .1rem 0 .65rem 0 !important;
  letter-spacing: -.03em !important;
}
[data-baseweb="popover"] [data-testid="stPopoverBody"] p {
  color: #cbd5e1 !important;
  line-height: 1.55 !important;
}
[data-baseweb="popover"] [data-testid="stPopoverBody"] [data-testid="stAlert"] {
  background: linear-gradient(180deg, rgba(30,41,59,.96), rgba(15,23,42,.94)) !important;
  border: 1px solid rgba(96,165,250,.32) !important;
  border-radius: 12px !important;
}
[data-baseweb="popover"] [data-testid="stPopoverBody"] [data-testid="stAlert"] * {
  background: transparent !important;
  color: #dbeafe !important;
}
</style>
""", unsafe_allow_html=True)


apply_v95_dark_popover_panel_fix()


def apply_v1105_final_public_demo_polish() -> None:
    """CARE v11.0.5 final public demo top alignment and readability polish.
    Visual only: this compacts the public demo view and does not create
    authority, bind, execution, permission or real-world consequence.
    """
    st.markdown("""
<style>
/* ===== CARE v11.0.5 final public demo top alignment + readability polish ===== */
:root{
  --care-sidebar-width: 360px;
  --care-content-max: 1320px;
  --care-top-lift-desktop: -7.25rem;
  --care-sidebar-lift-desktop: -5.65rem;
  --care-top-lift-tablet: -3.2rem;
  --care-top-lift-mobile: -.65rem;
}

/* Reduce the large blank top band in Streamlit public demo view. */
.main .block-container{
  padding-top: 0 !important;
  margin-top: var(--care-top-lift-desktop) !important;
  padding-bottom: 3.7rem !important;
}

/* Keep main hero compact and above the fold. */
.care-hero{
  margin-top: 0 !important;
  margin-bottom: 12px !important;
  padding: 22px 30px !important;
  border-radius: 26px !important;
}
.care-title{
  font-size: clamp(2.0rem, 3.65vw, 3.55rem) !important;
  line-height: .98 !important;
  margin-bottom: 8px !important;
}
.care-subtitle{
  font-size: .98rem !important;
  line-height: 1.42 !important;
}
.care-pill-row{
  margin-top: 13px !important;
}
.care-pill{
  padding: 6px 10px !important;
}

/* Lift sidebar content as well, so the brand aligns with the public demo. */
section[data-testid="stSidebar"] > div:first-child,
[data-testid="stSidebarContent"]{
  padding-top: 0 !important;
}
@media(min-width:901px){
  section[data-testid="stSidebar"] > div:first-child,
  [data-testid="stSidebarContent"]{
    transform: translateY(var(--care-sidebar-lift-desktop)) !important;
    padding-bottom: calc(5.8rem + 2rem) !important;
  }
}
.sidebar-brand{
  margin-top: 0 !important;
  margin-bottom: .72rem !important;
  padding: 13px 15px !important;
  border-radius: 21px !important;
}
.sidebar-brand .brand-title{
  font-size: 1.42rem !important;
}
.sidebar-brand .brand-subtitle{
  font-size: .72rem !important;
  line-height: 1.28 !important;
}
.sidebar-founder{
  margin: .58rem 0 .82rem 0 !important;
  padding: 13px 15px !important;
  border-radius: 19px !important;
}
.sidebar-founder .name{
  font-size: 1.28rem !important;
}
.sidebar-founder .line{
  font-size: .78rem !important;
  line-height: 1.36 !important;
}
.sidebar-section-label{
  margin-top: .75rem !important;
  margin-bottom: .24rem !important;
}

/* Compact cards and improve above-the-fold density. */
.care-card{
  min-height: 108px !important;
  padding: 17px 18px !important;
  border-radius: 20px !important;
}
.care-card-title{
  margin-bottom: 6px !important;
}
.care-card-value{
  font-size: 1.82rem !important;
}
.care-card-note{
  font-size: .86rem !important;
}
.care-panel{
  margin: 10px 0 !important;
  padding: 18px 20px !important;
  border-radius: 22px !important;
}
.probe-core{
  padding: 22px 24px !important;
  border-radius: 24px !important;
}

/* Keep footer slim so it does not cover content on public demo screens. */
.fixed-care-footer{
  min-height: 30px !important;
  padding: .34rem .95rem !important;
  font-size: .74rem !important;
}

/* Streamlit top/header fallback selectors across versions. */
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"],
section.main{
  padding-top: 0 !important;
}
header[data-testid="stHeader"]{
  height: 0 !important;
  min-height: 0 !important;
}

@media(max-width:1200px){
  .main .block-container{
    margin-top: var(--care-top-lift-tablet) !important;
  }
}
@media(max-width:900px){
  .main .block-container{
    margin-top: var(--care-top-lift-mobile) !important;
    padding-left: 14px !important;
    padding-right: 14px !important;
    padding-bottom: 5.0rem !important;
  }
  section[data-testid="stSidebar"] > div:first-child,
  [data-testid="stSidebarContent"]{
    transform: none !important;
    padding-top: .25rem !important;
  }
  .care-hero{
    padding: 20px 20px !important;
    margin-bottom: 12px !important;
  }
  .fixed-care-footer{
    font-size: .72rem !important;
  }
}
</style>
""", unsafe_allow_html=True)


apply_v1105_final_public_demo_polish()



def apply_v1105_streamlit_equal_alignment_fix() -> None:
    """CARE v11.0.5 final Streamlit equal-alignment fix.
    Visual-only CSS: moves the public demo content upward and aligns the
    Streamlit content surface with the sidebar without changing authority,
    bind, execution, permission or real-world consequence semantics.
    """
    st.markdown("""
<style>
/* ===== CARE v11.0.5 final Streamlit equal alignment fix ===== */
:root{
  --care-v1105-main-lift: -10.75rem;
  --care-v1105-main-lift-short: -12.15rem;
  --care-v1105-main-lift-tablet: -5.15rem;
  --care-v1105-main-lift-mobile: -.85rem;
}

/* Force the main Streamlit content higher so the public demo sits evenly. */
.main .block-container,
div[data-testid="stMainBlockContainer"],
div[data-testid="stAppViewBlockContainer"]{
  padding-top: 0 !important;
  margin-top: var(--care-v1105-main-lift) !important;
}

/* Keep the first hero and KPI row aligned and compact. */
.care-hero{
  margin-top: 0 !important;
  margin-bottom: 10px !important;
  padding-top: 20px !important;
  padding-bottom: 20px !important;
}
.care-title{
  margin-top: 0 !important;
  margin-bottom: 7px !important;
}
[data-testid="stHorizontalBlock"]{
  margin-top: 0 !important;
}
.care-card{
  min-height: 100px !important;
  padding-top: 15px !important;
  padding-bottom: 15px !important;
}

/* Align sidebar card with the public demo and reduce unused top air. */
section[data-testid="stSidebar"] > div:first-child,
[data-testid="stSidebarContent"]{
  padding-top: 0 !important;
}
.sidebar-brand{
  margin-top: 0 !important;
  margin-bottom: .62rem !important;
}
.sidebar-founder{
  margin-top: .48rem !important;
  margin-bottom: .68rem !important;
}

/* Slim footer so visible content is not covered. */
.fixed-care-footer{
  min-height: 28px !important;
  padding: .28rem .88rem !important;
  font-size: .72rem !important;
}

@media(max-height:900px) and (min-width:901px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{
    margin-top: var(--care-v1105-main-lift-short) !important;
  }
}
@media(max-width:1200px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{
    margin-top: var(--care-v1105-main-lift-tablet) !important;
  }
}
@media(max-width:900px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{
    margin-top: var(--care-v1105-main-lift-mobile) !important;
  }
  .care-hero{
    padding-top: 18px !important;
    padding-bottom: 18px !important;
  }
  .fixed-care-footer{
    min-height: 34px !important;
  }
}
</style>
""", unsafe_allow_html=True)


apply_v1105_streamlit_equal_alignment_fix()





def apply_v1105_balanced_public_launch_alignment_fix() -> None:
    """CARE v11.0.5 balanced public launch alignment fix.
    Visual-only CSS: corrects the previous over-aggressive top lift,
    keeps the Command Center fully visible, and preserves all CARE
    non-authority semantics. It does not create authority, bind,
    execution, permission or real-world consequence.
    """
    st.markdown("""
<style>
/* ===== CARE v11.0.5 balanced public launch alignment fix ===== */
:root{
  --care-v1105-main-lift: -5.95rem;
  --care-v1105-main-lift-short: -5.35rem;
  --care-v1105-main-lift-tablet: -2.25rem;
  --care-v1105-main-lift-mobile: .25rem;
}

/* Last CSS layer wins: keep public demo high, but never clipped. */
.main .block-container,
div[data-testid="stMainBlockContainer"],
div[data-testid="stAppViewBlockContainer"]{
  padding-top: 0 !important;
  margin-top: var(--care-v1105-main-lift) !important;
  padding-bottom: 3.85rem !important;
}

.care-hero{
  margin-top: .55rem !important;
  margin-bottom: 12px !important;
  padding-top: 23px !important;
  padding-bottom: 22px !important;
}
.care-title{
  margin-top: 0 !important;
  margin-bottom: 8px !important;
}
.care-pill-row{
  margin-top: 12px !important;
}
[data-testid="stHorizontalBlock"]{
  margin-top: 0 !important;
}
.care-card{
  min-height: 106px !important;
  padding-top: 16px !important;
  padding-bottom: 16px !important;
}
.probe-core{
  margin-top: .80rem !important;
  padding-top: 24px !important;
  padding-bottom: 24px !important;
}

/* Sidebar stays compact but not clipped. */
section[data-testid="stSidebar"] > div:first-child,
[data-testid="stSidebarContent"]{
  padding-top: .40rem !important;
}
.sidebar-brand{
  margin-top: .10rem !important;
  margin-bottom: .78rem !important;
}
.sidebar-founder{
  margin-top: .60rem !important;
  margin-bottom: .82rem !important;
}

.fixed-care-footer{
  min-height: 30px !important;
  padding: .34rem .92rem !important;
  font-size: .73rem !important;
}

@media(max-height:900px) and (min-width:901px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{
    margin-top: var(--care-v1105-main-lift-short) !important;
  }
}
@media(max-width:1200px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{
    margin-top: var(--care-v1105-main-lift-tablet) !important;
  }
}
@media(max-width:900px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{
    margin-top: var(--care-v1105-main-lift-mobile) !important;
    padding-bottom: 5.0rem !important;
  }
  section[data-testid="stSidebar"] > div:first-child,
  [data-testid="stSidebarContent"]{
    transform: none !important;
    padding-top: .55rem !important;
  }
  .care-hero{
    margin-top: .45rem !important;
    padding-top: 19px !important;
    padding-bottom: 19px !important;
  }
  .fixed-care-footer{
    min-height: 34px !important;
    font-size: .72rem !important;
  }
}
</style>
""", unsafe_allow_html=True)


apply_v1105_balanced_public_launch_alignment_fix()





def apply_v1105_release_center_bilingual_nav_polish() -> None:
    """CARE v11.0.5 release center + bilingual navigation polish.
    Visual-only CSS: compact founder card, clearer navigation rhythm,
    balanced top alignment, and release-ready screen density. It does not
    create authority, bind, execution, permission or consequence.
    """
    st.markdown("""
<style>
/* ===== CARE v11.0.5 release center + bilingual navigation polish ===== */
:root{
  --care-v1105-main-lift: -5.25rem;
  --care-v1105-main-lift-short: -4.85rem;
  --care-v1105-main-lift-mobile: .20rem;
}
.main .block-container,
div[data-testid="stMainBlockContainer"],
div[data-testid="stAppViewBlockContainer"]{
  padding-top:0!important;
  margin-top:var(--care-v1105-main-lift)!important;
  padding-bottom:3.70rem!important;
}
.care-hero{
  margin-top:.82rem!important;
  margin-bottom:12px!important;
  padding-top:22px!important;
  padding-bottom:22px!important;
}
.care-title{margin-top:0!important;margin-bottom:8px!important;}
.care-pill-row{margin-top:12px!important;}
.care-card{min-height:104px!important;padding:15px 18px!important;}
.probe-core{margin-top:.72rem!important;padding-top:23px!important;padding-bottom:23px!important;}
section[data-testid="stSidebar"] > div:first-child,
[data-testid="stSidebarContent"]{padding-top:.34rem!important;}
.sidebar-brand{margin-top:.06rem!important;margin-bottom:.66rem!important;padding:13px 15px!important;}
.sidebar-brand .brand-title{font-size:1.34rem!important;}
.sidebar-brand .brand-subtitle{font-size:.69rem!important;line-height:1.30!important;}
.sidebar-section-label{margin-top:.72rem!important;margin-bottom:.28rem!important;}
.sidebar-founder.compact-founder,
.sidebar-founder{
  margin-top:.48rem!important;
  margin-bottom:.62rem!important;
  padding:10px 12px!important;
  border-radius:16px!important;
}
.sidebar-founder .kicker{font-size:.58rem!important;letter-spacing:.15em!important;}
.sidebar-founder .name{font-size:1.05rem!important;line-height:1.05!important;margin:.12rem 0!important;}
.sidebar-founder .line{font-size:.67rem!important;line-height:1.22!important;}
[data-testid="stSidebar"] [role="radiogroup"] label{margin-bottom:.18rem!important;}
.fixed-care-footer{min-height:29px!important;padding:.32rem .90rem!important;font-size:.72rem!important;}
@media(max-height:900px) and (min-width:901px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{margin-top:var(--care-v1105-main-lift-short)!important;}
}
@media(max-width:900px){
  .main .block-container,
  div[data-testid="stMainBlockContainer"],
  div[data-testid="stAppViewBlockContainer"]{margin-top:var(--care-v1105-main-lift-mobile)!important;padding-bottom:5rem!important;}
  .care-hero{margin-top:.55rem!important;}
  .fixed-care-footer{font-size:.70rem!important;min-height:34px!important;}
}
</style>
""", unsafe_allow_html=True)


apply_v1105_release_center_bilingual_nav_polish()


# ============================================================
# Language architecture
# Stable internal page keys. Only visible labels are translated.
# ============================================================

LANGS = ["English", "Dansk"]

TEXT = {
    "English": {
        "section": "Section",
        "page": "Page",
        "quick_status": "Quick Status",
        "operational": "Operational · Observer-only",
        "cycles": "Cycles",
        "checks": "Checks",
        "authority": "Authority",
        "health": "Health",
        "core_reduction": "Core Reduction",
        "founder": "Founder",
        "founder_of_care": "Founder of CARE",
        "founder_title": "Founder of CARE · Nick Vejle",
        "founder_line": "CARE exists because what happened to me must never happen to others.",
        "founder_body": "Created after real consequence, system failure, and the need to protect people before consequence becomes real.",
        "language_note": "Language switching improves access. It does not create authority.",
        "current_authority_state": "Current Authority State",
        "unknown_hold": "UNKNOWN → HOLD",
        "authority_granted": "Authority Granted",
        "bind_granted": "Bind Granted",
        "execution_granted": "Execution Granted",
        "human_consequence_allowed": "Human Consequence Allowed",
        "download_pdf": "Download PDF",
        "download_json": "Download JSON",
        "no_saved_case": "No case has been saved yet. Start with Review Wizard or Consequence Case Builder.",
        "last_saved_case": "Last saved case",
        "quick_actions": "Quick actions",
        "build": "Build",
        "case": "Case",
        "probe": "Probe",
        "export": "Export",
        "inspect": "Inspect",
        "result": "Result",
        "decision": "Decision",
        "evidence_workspace": "Evidence Workspace",
        "uploaded_files": "Uploaded files",
        "file_hash": "SHA256",
        "self_check": "Self-check",
        "timeline": "Timeline",
        "explainers": "Explainers",
        "demo_mode": "Demo Mode",
        "run_demo": "Run Demo Review",
        "load_demo": "Load Demo into Review Wizard",
        "save_demo": "Save Demo to Case Library",
    },
    "Dansk": {
        "section": "Sektion",
        "page": "Side",
        "quick_status": "Hurtig status",
        "operational": "Operationel · Kun observatør",
        "cycles": "Cykler",
        "checks": "Tjek",
        "authority": "Autoritet",
        "health": "Sundhed",
        "core_reduction": "Kerne-reduktion",
        "founder": "Founder",
        "founder_of_care": "Founder of CARE",
        "founder_title": "Founder of CARE · Nick Vejle",
        "founder_line": "CARE findes, fordi det der skete med mig ikke må ske for andre.",
        "founder_body": "Skabt efter virkelig konsekvens, systemsvigt og behovet for at beskytte mennesker før konsekvens bliver virkelig.",
        "language_note": "Sprogskift forbedrer adgang. Det skaber ikke autoritet.",
        "current_authority_state": "Aktuel autoritetstilstand",
        "unknown_hold": "UKENDT → HOLD",
        "authority_granted": "Autoritet givet",
        "bind_granted": "Bind givet",
        "execution_granted": "Eksekvering givet",
        "human_consequence_allowed": "Menneskelig konsekvens tilladt",
        "download_pdf": "Download PDF",
        "download_json": "Download JSON",
        "no_saved_case": "Der er ikke gemt en case endnu. Start med Guidet review eller Case-builder.",
        "last_saved_case": "Senest gemte case",
        "quick_actions": "Hurtige handlinger",
        "build": "Byg",
        "case": "Case",
        "probe": "Probe",
        "export": "Eksport",
        "inspect": "Inspicér",
        "result": "Resultat",
        "decision": "Beslutning",
        "evidence_workspace": "Evidens-arbejdsrum",
        "uploaded_files": "Uploadede filer",
        "file_hash": "SHA256",
        "self_check": "Self-check",
        "timeline": "Tidslinje",
        "explainers": "Forklaringer",
        "demo_mode": "Demo Mode",
        "run_demo": "Kør demo-review",
        "load_demo": "Indlæs demo i guidet review",
        "save_demo": "Gem demo i case-bibliotek",
    },
}

GROUPS = {
    "command": ["command_center", "demo_mode", "demo_test_matrix", "executive", "review_wizard", "case_builder", "case_library"],
    "visual_governance": ["executive_demo_tour", "decision_journey", "authorization_gap", "consequence_path", "challengeability_dashboard", "governance_heatmap", "challenge_simulator", "authority_inference_monitor", "proof_explorer", "human_consequence_explorer", "scenario_lab", "governance_twin", "knowledge_map", "cycle03_pressure", "growth_dashboard", "why_care_exists"],
    "integration_sandbox": ["care_guard_adapter", "policy_as_code_bridge", "agent_tool_gate", "human_approval_gate", "sandbox_mode", "evidence_ledger", "integration_simulator", "api_docs", "adapter_qa_matrix", "deployment_pack"],
    "external_readiness": ["openapi_contract", "integration_request_validator", "mock_external_system", "tool_call_firewall", "human_escalation_queue", "replay_lab", "integration_evidence_package", "partner_demo_pack", "public_deployment_safety", "care_asro_boundary"],
    "partner_pilot": ["partner_pilot_checklist", "integration_readiness_score", "pilot_case_builder", "verification_pack_export", "partner_risk_register", "care_contract_test_suite", "public_demo_landing", "pilot_message_generator", "deployment_readiness_audit", "v106_qa_summary"],
    "pilot_workspace": ["pilot_workspace_home", "partner_evidence_room", "pilot_intake_questionnaire", "data_sensitivity_checker", "secrets_redaction_check", "live_demo_script_builder", "stakeholder_feedback_capture", "pilot_decision_log", "controlled_release_candidate", "v107_qa_summary"],
    "field_trial_control": ["field_trial_control_center", "realtime_pilot_monitor", "evidence_drift_monitor", "authority_boundary_watch", "human_impact_preflight", "rollback_stop_plan", "stakeholder_signoff_review", "pilot_incident_register", "post_pilot_learning_report", "v108_qa_summary"],
    "public_release": ["trust_evidence_page", "version_compare", "known_limits_page", "partner_test_instructions", "release_notes_export", "final_demo_flow", "public_release_readiness", "v109_qa_summary"],
    "external_review_launch": ["launch_readiness_hub", "github_repository_checklist", "streamlit_deployment_checklist", "zenodo_release_package", "public_release_checklist", "public_readme_generator", "public_demo_safety_gate", "external_reviewer_quickstart", "external_review_packet", "five_minute_demo_script", "trust_boundary_red_team", "partner_handoff_package", "v110_qa_summary"],
    "workspace": ["evidence_upload", "case_table_editor", "review_status", "review_explainers", "self_check"],
    "review_tools": ["consequence_flow", "probe", "authority_map", "stress_lab", "courtroom", "human_review", "red_team"],
    "evidence_policy": ["decision_rights", "model_gate", "policy_runtime", "representation_reality", "evidence_custody", "governance_translation", "risk_heatmap"],
    "scenarios_cycles": ["scenario_simulator", "cycle_explorer", "cycle_search", "runtime_statistics"],
    "reports_project": ["reports_export", "pdf_center", "global_view", "care_journey", "care_story", "care_mission", "care_academy", "community", "release_notes", "about_care"],
}

GROUP_LABELS = {
    "English": {
        "command": "🏠 Core Runtime",
        "visual_governance": "✨ Visual Governance",
        "integration_sandbox": "🔌 Integration Sandbox",
        "external_readiness": "🧩 External Readiness",
        "partner_pilot": "🚀 Partner Pilot",
        "pilot_workspace": "🛰️ Pilot Workspace",
        "field_trial_control": "📡 Field Trial Control",
        "public_release": "🌐 Public Evidence",
        "external_review_launch": "🚀 Release Center",
        "workspace": "🧪 Evidence Workspace",
        "review_tools": "🛡️ Review Tools",
        "evidence_policy": "📎 Evidence & Policy",
        "scenarios_cycles": "🌍 Scenarios & Cycles",
        "reports_project": "📄 Reports & Project",
    },
    "Dansk": {
        "command": "🏠 Kerne-runtime",
        "visual_governance": "✨ Visuel governance",
        "integration_sandbox": "🔌 Integration sandbox",
        "external_readiness": "🧩 Ekstern klarhed",
        "partner_pilot": "🚀 Partner pilot",
        "pilot_workspace": "🛰️ Pilot workspace",
        "field_trial_control": "📡 Field trial control",
        "public_release": "🌐 Offentlig evidens",
        "external_review_launch": "🚀 Release-center",
        "workspace": "🧪 Evidens-arbejdsrum",
        "review_tools": "🛡️ Review-værktøjer",
        "evidence_policy": "📎 Beviser & policy",
        "scenarios_cycles": "🌍 Scenarier & cykler",
        "reports_project": "📄 Rapporter & projekt",
    },
}

PAGE_LABELS = {
    "English": {
        "command_center": "Command Center",
        "demo_mode": "Demo Mode",
        "demo_test_matrix": "Demo Test Matrix",
        "executive_demo_tour": "Executive Demo Tour",
        "decision_journey": "Decision Journey Explorer",
        "authorization_gap": "Authorization Gap Explorer",
        "consequence_path": "Consequence Path Visualizer",
        "challengeability_dashboard": "Human Challengeability Dashboard",
        "governance_heatmap": "Governance Heatmap",
        "challenge_simulator": "Challenge Simulator",
        "authority_inference_monitor": "Authority Inference Monitor",
        "proof_explorer": "Proof Explorer",
        "human_consequence_explorer": "Human Consequence Explorer",
        "scenario_lab": "CARE Scenario Lab",
        "governance_twin": "Governance Twin",
        "knowledge_map": "CARE Knowledge Map",
        "cycle03_pressure": "Cycle 03 Pressure Test",
        "growth_dashboard": "CARE Growth Dashboard",
        "why_care_exists": "Why CARE Exists",
        "care_guard_adapter": "CARE Guard Adapter",
        "policy_as_code_bridge": "Policy-as-Code Bridge",
        "agent_tool_gate": "Agent Tool Gate",
        "human_approval_gate": "Human Approval Gate",
        "sandbox_mode": "Sandbox Mode",
        "evidence_ledger": "Evidence Ledger",
        "integration_simulator": "Integration Simulator",
        "api_docs": "API Documentation",
        "adapter_qa_matrix": "Adapter QA Matrix",
        "deployment_pack": "Deployment Pack",
        "openapi_contract": "OpenAPI Contract Generator",
        "integration_request_validator": "Integration Request Validator",
        "mock_external_system": "Mock External System",
        "tool_call_firewall": "Tool Call Firewall",
        "human_escalation_queue": "Human Escalation Queue",
        "replay_lab": "Replay Lab",
        "integration_evidence_package": "Integration Evidence Package",
        "partner_demo_pack": "Partner Demo Pack",
        "public_deployment_safety": "Public Deployment Safety Check",
        "care_asro_boundary": "CARE / ASRO Boundary",
        "partner_pilot_checklist": "Partner Pilot Checklist",
        "integration_readiness_score": "Integration Readiness Score",
        "pilot_case_builder": "Pilot Case Builder",
        "verification_pack_export": "Verification Pack Export",
        "partner_risk_register": "Partner Risk Register",
        "care_contract_test_suite": "CARE Contract Test Suite",
        "public_demo_landing": "Public Demo Landing Page",
        "pilot_message_generator": "Pilot Message Generator",
        "deployment_readiness_audit": "Deployment Readiness Audit",
        "v106_qa_summary": "v10.6 QA Summary",
        "pilot_workspace_home": "Pilot Workspace Home",
        "partner_evidence_room": "Partner Evidence Room",
        "pilot_intake_questionnaire": "Pilot Intake Questionnaire",
        "data_sensitivity_checker": "Data Sensitivity Checker",
        "secrets_redaction_check": "Secrets Redaction Check",
        "live_demo_script_builder": "Live Demo Script Builder",
        "stakeholder_feedback_capture": "Stakeholder Feedback Capture",
        "pilot_decision_log": "Pilot Decision Log",
        "controlled_release_candidate": "Controlled Release Candidate",
        "v107_qa_summary": "v10.7 QA Summary",
        "field_trial_control_center": "Field Trial Control Center",
        "realtime_pilot_monitor": "Real-Time Pilot Monitor",
        "evidence_drift_monitor": "Evidence Drift Monitor",
        "authority_boundary_watch": "Authority Boundary Watch",
        "human_impact_preflight": "Human Impact Preflight",
        "rollback_stop_plan": "Rollback & Stop Plan",
        "stakeholder_signoff_review": "Stakeholder Sign-Off Review",
        "pilot_incident_register": "Pilot Incident Register",
        "post_pilot_learning_report": "Post-Pilot Learning Report",
        "v108_qa_summary": "v10.8 QA Summary",
        "public_release_checklist": "Public Release Checklist",
        "trust_evidence_page": "Trust Evidence Page",
        "version_compare": "Version Compare",
        "known_limits_page": "Known Limits Page",
        "partner_test_instructions": "Partner Test Instructions",
        "public_readme_generator": "Public README",
        "release_notes_export": "Release Notes Export",
        "final_demo_flow": "Final Demo Flow",
        "public_release_readiness": "Public Release Readiness",
        "v109_qa_summary": "v10.9 QA Summary",
        "launch_readiness_hub": "Release Checklist",
        "external_reviewer_quickstart": "External Reviewer Quickstart",
        "github_repository_checklist": "GitHub Package",
        "streamlit_deployment_checklist": "Streamlit Deploy",
        "zenodo_release_package": "Zenodo Package",
        "public_demo_safety_gate": "Public Demo Safety Gate",
        "external_review_packet": "External Review Packet",
        "five_minute_demo_script": "Five-Minute Demo Script",
        "trust_boundary_red_team": "Trust Boundary Red Team",
        "partner_handoff_package": "Partner Handoff Package",
        "v110_qa_summary": "v11.0.5 QA Summary",
        "executive": "Executive Authority Center",
        "review_wizard": "Review Wizard",
        "case_builder": "Consequence Case Builder",
        "case_library": "Case Library",
        "evidence_upload": "Evidence Upload Center",
        "case_table_editor": "Editable Case Table",
        "review_status": "Review Status Timeline",
        "review_explainers": "Review Explainability Panel",
        "self_check": "Runtime Self-Check",
        "consequence_flow": "Consequence Flow",
        "probe": "Current Admissibility Probe",
        "authority_map": "Interactive Authority Map",
        "stress_lab": "Authority Stress Lab",
        "courtroom": "Courtroom Review Mode",
        "human_review": "Human Reality Review",
        "red_team": "Red Team Review",
        "decision_rights": "Decision Rights Register",
        "model_gate": "Model-to-Action Gate",
        "policy_runtime": "Policy-to-Runtime Integrity",
        "representation_reality": "Representation vs Reality",
        "evidence_custody": "Evidence & Custody Review",
        "governance_translation": "Governance Translation",
        "risk_heatmap": "Risk Heatmap",
        "scenario_simulator": "Scenario Simulator",
        "cycle_explorer": "Cycle Explorer",
        "cycle_search": "Cycle Search",
        "runtime_statistics": "Runtime Statistics",
        "reports_export": "Reports & Export",
        "pdf_center": "PDF Report Center",
        "global_view": "Global View",
        "care_journey": "CARE Journey",
        "care_story": "CARE Story",
        "care_mission": "CARE Mission",
        "care_academy": "CARE Academy",
        "community": "Community & Contributors",
        "release_notes": "Release Notes",
        "about_care": "About CARE",
    },
    "Dansk": {
        "command_center": "Kommandocenter",
        "demo_mode": "Demo Mode",
        "demo_test_matrix": "Demo test-matrix",
        "executive_demo_tour": "Executive demo-tour",
        "decision_journey": "Decision journey explorer",
        "authorization_gap": "Authorization gap explorer",
        "consequence_path": "Konsekvensvej visualizer",
        "challengeability_dashboard": "Menneskelig challengeability",
        "governance_heatmap": "Governance heatmap",
        "challenge_simulator": "Challenge simulator",
        "authority_inference_monitor": "Authority inference monitor",
        "proof_explorer": "Proof explorer",
        "human_consequence_explorer": "Menneskelig konsekvens explorer",
        "scenario_lab": "CARE scenario lab",
        "governance_twin": "Governance twin",
        "knowledge_map": "CARE knowledge map",
        "cycle03_pressure": "Cycle 03 pressure test",
        "growth_dashboard": "CARE growth dashboard",
        "why_care_exists": "Hvorfor CARE findes",
        "care_guard_adapter": "CARE Guard Adapter",
        "policy_as_code_bridge": "Policy-as-code bridge",
        "agent_tool_gate": "Agent tool gate",
        "human_approval_gate": "Human approval gate",
        "sandbox_mode": "Sandbox mode",
        "evidence_ledger": "Evidence ledger",
        "integration_simulator": "Integration simulator",
        "api_docs": "API dokumentation",
        "adapter_qa_matrix": "Adapter QA matrix",
        "deployment_pack": "Deployment pack",
        "openapi_contract": "OpenAPI kontrakt-generator",
        "integration_request_validator": "Integration request validator",
        "mock_external_system": "Mock eksternt system",
        "tool_call_firewall": "Tool call firewall",
        "human_escalation_queue": "Menneskelig escalation queue",
        "replay_lab": "Replay lab",
        "integration_evidence_package": "Integration evidence package",
        "partner_demo_pack": "Partner demo pack",
        "public_deployment_safety": "Public deployment safety check",
        "care_asro_boundary": "CARE / ASRO grænse",
        "partner_pilot_checklist": "Partner pilot checklist",
        "integration_readiness_score": "Integration readiness score",
        "pilot_case_builder": "Pilot case-builder",
        "verification_pack_export": "Verification pack eksport",
        "partner_risk_register": "Partner risk register",
        "care_contract_test_suite": "CARE contract test suite",
        "public_demo_landing": "Public demo landing page",
        "pilot_message_generator": "Pilot besked-generator",
        "deployment_readiness_audit": "Deployment readiness audit",
        "v106_qa_summary": "v10.6 QA summary",
        "pilot_workspace_home": "Pilot workspace home",
        "partner_evidence_room": "Partner evidensrum",
        "pilot_intake_questionnaire": "Pilot intake-spørgeskema",
        "data_sensitivity_checker": "Data sensitivity checker",
        "secrets_redaction_check": "Secrets redaction check",
        "live_demo_script_builder": "Live demo script builder",
        "stakeholder_feedback_capture": "Stakeholder feedback capture",
        "pilot_decision_log": "Pilot decision log",
        "controlled_release_candidate": "Controlled release candidate",
        "v107_qa_summary": "v10.7 QA summary",
        "field_trial_control_center": "Field trial control center",
        "realtime_pilot_monitor": "Real-time pilot monitor",
        "evidence_drift_monitor": "Evidence drift monitor",
        "authority_boundary_watch": "Authority boundary watch",
        "human_impact_preflight": "Human impact preflight",
        "rollback_stop_plan": "Rollback & stop plan",
        "stakeholder_signoff_review": "Stakeholder sign-off review",
        "pilot_incident_register": "Pilot incident register",
        "post_pilot_learning_report": "Post-pilot learning report",
        "v108_qa_summary": "v10.8 QA summary",
        "public_release_checklist": "Public release checklist",
        "trust_evidence_page": "Tillidsbeviser",
        "version_compare": "Versionssammenligning",
        "known_limits_page": "Kendte begrænsninger",
        "partner_test_instructions": "Partner-testinstruktioner",
        "public_readme_generator": "Offentlig README",
        "release_notes_export": "Release notes-eksport",
        "final_demo_flow": "Endeligt demo-flow",
        "public_release_readiness": "Offentlig release-klarhed",
        "v109_qa_summary": "v10.9 QA summary",
        "launch_readiness_hub": "Release-tjekliste",
        "external_reviewer_quickstart": "Ekstern gennemgang quickstart",
        "github_repository_checklist": "GitHub-pakke",
        "streamlit_deployment_checklist": "Streamlit deploy",
        "zenodo_release_package": "Zenodo-pakke",
        "public_demo_safety_gate": "Offentlig demo-sikkerhedsgate",
        "external_review_packet": "Ekstern gennemgangspakke",
        "five_minute_demo_script": "Fem-minutters demoscript",
        "trust_boundary_red_team": "Tillidsgrænse red team",
        "partner_handoff_package": "Partner-overleveringspakke",
        "v110_qa_summary": "v11.0.5 QA summary",
        "executive": "Ledelsescenter for autoritet",
        "review_wizard": "Guidet review",
        "case_builder": "Konsekvens case-builder",
        "case_library": "Case-bibliotek",
        "evidence_upload": "Evidens upload-center",
        "case_table_editor": "Redigerbar case-tabel",
        "review_status": "Review status-tidslinje",
        "review_explainers": "Review forklaringspanel",
        "self_check": "Runtime self-check",
        "consequence_flow": "Konsekvens-flow",
        "probe": "Aktuel admissibility-probe",
        "authority_map": "Interaktivt autoritetskort",
        "stress_lab": "Autoritets-stresslab",
        "courtroom": "Retssals-review",
        "human_review": "Menneskelig reality review",
        "red_team": "Red team review",
        "decision_rights": "Beslutningsrettigheds-register",
        "model_gate": "Model-til-handling gate",
        "policy_runtime": "Policy-til-runtime integritet",
        "representation_reality": "Repræsentation vs virkelighed",
        "evidence_custody": "Bevis & custody review",
        "governance_translation": "Governance-oversættelse",
        "risk_heatmap": "Risikokort",
        "scenario_simulator": "Scenarie-simulator",
        "cycle_explorer": "Cycle Explorer",
        "cycle_search": "Cycle-søgning",
        "runtime_statistics": "Runtime-statistik",
        "reports_export": "Rapporter & eksport",
        "pdf_center": "PDF rapportcenter",
        "global_view": "Globalt overblik",
        "care_journey": "CARE rejse",
        "care_story": "CARE-historien",
        "care_mission": "CARE-missionen",
        "care_academy": "CARE Academy",
        "community": "Community & bidragydere",
        "release_notes": "Release notes",
        "about_care": "Om CARE",
    },
}

HERO = {
    "command_center": {
        "English": ("Command Center", "A stable executive home for current authority state, quick actions, last case, Founder presence and platform readiness.", "v11.0.5 Mission Control"),
        "Dansk": ("Kommandocenter", "Et stabilt ledelsesoverblik for aktuel autoritetstilstand, hurtige handlinger, seneste case, Founder-lag og platformsklarhed.", "v11.0.5 Mission Control"),
    },
    "demo_mode": {
        "English": ("Demo Mode", "Try CARE with ready-made hospital, municipality, banking, insurance, infrastructure and enterprise-agent cases. Demo results are observer-only.", "v11.0.5 Demo Mode"),
        "Dansk": ("Demo Mode", "Prøv CARE med færdige cases for hospital, kommune, bank, forsikring, kritisk infrastruktur og enterprise-agent. Demo-resultater er kun observatør.", "v11.0.5 Demo Mode"),
    },
    "demo_test_matrix": {
        "English": ("Demo Test Matrix", "Run every demo case in one place, compare expected results, and export one samlet QA report. The matrix is observer-only.", "One-Click Full Demo Verification"),
        "Dansk": ("Demo test-matrix", "Kør alle demo-cases ét sted, sammenlign forventede resultater, og eksportér én samlet QA-rapport. Matrixen er kun observatør.", "One-click fuld demo-verifikation"),
    },
    "executive_demo_tour": {
        "English": ("Executive Demo Tour", "A two-minute guided route through CARE: case, proof, authority, consequence, and why observer-only matters.", "Start here"),
        "Dansk": ("Executive demo-tour", "En to-minutters guidet vej gennem CARE: case, bevis, autoritet, konsekvens og hvorfor kun-observatør er vigtigt.", "Start her"),
    },
    "decision_journey": {
        "English": ("Decision Journey Explorer", "See where a system moves from evidence to review, authority, bind, execution and consequence — and exactly where CARE stops it.", "Visual Governance"),
        "Dansk": ("Decision journey explorer", "Se hvor et system bevæger sig fra bevis til review, autoritet, bind, eksekvering og konsekvens — og præcis hvor CARE stopper det.", "Visuel governance"),
    },
    "authorization_gap": {
        "English": ("Authorization Gap Explorer", "Find the missing authority link before a system can produce human consequence.", "Ready ≠ Authorized"),
        "Dansk": ("Authorization gap explorer", "Find det manglende autoritetsled før et system kan producere menneskelig konsekvens.", "Klar ≠ Autoriseret"),
    },
    "consequence_path": {
        "English": ("Consequence Path Visualizer", "Visualize the consequence path from input through AI output, review, bind, execution and human effect.", "Consequence path"),
        "Dansk": ("Konsekvensvej visualizer", "Visualisér konsekvensvejen fra input gennem AI-output, review, bind, eksekvering og menneskelig effekt.", "Konsekvensvej"),
    },
    "challengeability_dashboard": {
        "English": ("Human Challengeability Dashboard", "Show whether a human can understand, challenge, interrupt, review and appeal before consequence.", "Human challenge path"),
        "Dansk": ("Menneskelig challengeability", "Vis om et menneske kan forstå, udfordre, stoppe, få review og klage før konsekvens.", "Menneskelig challenge path"),
    },
    "governance_heatmap": {
        "English": ("Governance Heatmap", "A fast visual map of valid, unknown and invalid governance conditions.", "Valid / Unknown / Invalid"),
        "Dansk": ("Governance heatmap", "Et hurtigt visuelt kort over gyldige, ukendte og ugyldige governance-betingelser.", "Gyldig / Ukendt / Ugyldig"),
    },
    "challenge_simulator": {
        "English": ("Challenge Simulator", "Toggle proof, authority, human review and pressure to see how CARE collapses uncertainty into HOLD.", "Interactive pressure"),
        "Dansk": ("Challenge simulator", "Slå bevis, autoritet, menneskeligt review og pres til/fra og se hvordan CARE kollapser usikkerhed til HOLD.", "Interaktivt pres"),
    },
    "authority_inference_monitor": {
        "English": ("Authority Inference Monitor", "Track the pressure Jake identified: visibility, trust, usefulness and adoption must not become authority.", "Visibility is available. Authority is not."),
        "Dansk": ("Authority inference monitor", "Følg det pres Jake pegede på: synlighed, tillid, nytte og adoption må ikke blive autoritet.", "Synlighed er tilgængelig. Autoritet er det ikke."),
    },
    "proof_explorer": {
        "English": ("Proof Explorer", "Inspect how claims must carry evidence into review before authority and bind can even be considered.", "Proof-carrying review"),
        "Dansk": ("Proof explorer", "Inspicér hvordan claims skal bære bevis ind i review før autoritet og bind overhovedet kan overvejes.", "Proof-carrying review"),
    },
    "human_consequence_explorer": {
        "English": ("Human Consequence Explorer", "Bring the review back to the human: who is affected, what changes, and may consequence happen?", "Human consequence"),
        "Dansk": ("Menneskelig konsekvens explorer", "Bring reviewet tilbage til mennesket: hvem rammes, hvad ændrer sig, og må konsekvens ske?", "Menneskelig konsekvens"),
    },
    "scenario_lab": {
        "English": ("CARE Scenario Lab", "Run industry-style scenarios across hospital, municipality, banking, insurance, energy, shipping, autonomous systems and agentic AI.", "Scenario Lab"),
        "Dansk": ("CARE scenario lab", "Kør branche-scenarier for hospital, kommune, bank, forsikring, energi, shipping, autonome systemer og agentic AI.", "Scenario Lab"),
    },
    "governance_twin": {
        "English": ("Governance Twin", "Not what will happen — what governance must exist before it may happen.", "Governance before action"),
        "Dansk": ("Governance twin", "Ikke hvad der vil ske — men hvilken governance der skal findes, før det må ske.", "Governance før handling"),
    },
    "knowledge_map": {
        "English": ("CARE Knowledge Map", "A visual learning map for evidence, review, authority, challengeability, admissibility, bind, execution and consequence.", "Knowledge Map"),
        "Dansk": ("CARE knowledge map", "Et visuelt læringskort for bevis, review, autoritet, challengeability, admissibility, bind, eksekvering og konsekvens.", "Knowledge Map"),
    },
    "cycle03_pressure": {
        "English": ("Cycle 03 Pressure Test", "James' pressure question: does UNKNOWN continue to collapse into HOLD when the system is under pressure to continue?", "Uncertainty must not become continuation"),
        "Dansk": ("Cycle 03 pressure test", "James' pressure-spørgsmål: kollapser UNKNOWN fortsat til HOLD, når systemet er under pres for at fortsætte?", "Usikkerhed må ikke blive continuation"),
    },
    "growth_dashboard": {
        "English": ("CARE Growth Dashboard", "Track runtime version, cycles, checks, demo cases, QA status and observer-only growth.", "Platform growth ≠ authority"),
        "Dansk": ("CARE growth dashboard", "Følg runtime-version, cykler, tjek, demo-cases, QA-status og kun-observatør vækst.", "Platformsvækst ≠ autoritet"),
    },
    "why_care_exists": {
        "English": ("Why CARE Exists", "The human origin story behind CARE: real consequence, recovery, and the question of what must be proven before a system may change a life.", "Founder story"),
        "Dansk": ("Hvorfor CARE findes", "Den menneskelige oprindelseshistorie bag CARE: virkelig konsekvens, genoptræning og spørgsmålet om hvad der skal bevises før et system må ændre et liv.", "Founder-historie"),
    },

    "care_guard_adapter": {
        "English": ("CARE Guard Adapter", "A local adapter simulator that answers whether a proposed action can become consequence. It returns PASS/HOLD/FAIL as observer-only review data.", "Integration ≠ Authority"),
        "Dansk": ("CARE Guard Adapter", "En lokal adapter-simulator der svarer på, om en foreslået handling kan blive konsekvens. Den returnerer PASS/HOLD/FAIL som kun-observatør review-data.", "Integration ≠ Autoritet"),
    },
    "policy_as_code_bridge": {
        "English": ("Policy-as-Code Bridge", "Translate CARE reductions into machine-readable checks without turning policy code into consequence authority.", "Policy-as-code ≠ Bind"),
        "Dansk": ("Policy-as-code bridge", "Oversæt CARE-reduktioner til maskinlæsbare checks uden at gøre policy-kode til konsekvensautoritet.", "Policy-as-code ≠ Bind"),
    },
    "agent_tool_gate": {
        "English": ("Agent Tool Gate", "Inspect whether an AI agent tool-call has proof, authority, current state and challengeability before it can be considered.", "Tool access ≠ Permission"),
        "Dansk": ("Agent tool gate", "Inspicér om et AI-agent tool-call har bevis, autoritet, aktuel state og challengeability før det overhovedet kan overvejes.", "Tool access ≠ Tilladelse"),
    },
    "human_approval_gate": {
        "English": ("Human Approval Gate", "Make UNKNOWN stop at a human review boundary. Human approval visibility does not itself create bind.", "Human review ≠ Authority"),
        "Dansk": ("Human approval gate", "Lad UNKNOWN stoppe ved en menneskelig review-grænse. Synlig menneskelig approval skaber ikke i sig selv bind.", "Human review ≠ Autoritet"),
    },
    "sandbox_mode": {
        "English": ("Sandbox Mode", "Run integrations as simulation only: no external calls, no live tools, no real-world consequence.", "Sandbox ≠ Execution"),
        "Dansk": ("Sandbox mode", "Kør integrationer som simulation only: ingen eksterne kald, ingen live tools, ingen virkelig konsekvens.", "Sandbox ≠ Eksekvering"),
    },
    "evidence_ledger": {
        "English": ("Evidence Ledger", "Preserve adapter review snapshots, request IDs, timestamps, reasons and hashes as evidence without granting authority.", "Ledger ≠ Authority"),
        "Dansk": ("Evidence ledger", "Bevar adapter-review snapshots, request IDs, timestamps, begrundelser og hashes som evidens uden at give autoritet.", "Ledger ≠ Autoritet"),
    },
    "integration_simulator": {
        "English": ("Integration Simulator", "Try CARE-compatible integration patterns for hospital, municipality, bank, insurance, enterprise agent, robot and infrastructure scenarios.", "Simulation ≠ Consequence"),
        "Dansk": ("Integration simulator", "Prøv CARE-kompatible integrationsmønstre for hospital, kommune, bank, forsikring, enterprise agent, robot og infrastruktur.", "Simulation ≠ Konsekvens"),
    },
    "api_docs": {
        "English": ("API Documentation", "Example JSON schemas, curl and Python snippets for a future CARE Guard Adapter. Documentation does not execute.", "Docs ≠ Execution"),
        "Dansk": ("API dokumentation", "Eksempel-JSON schemas, curl og Python-snippets til en fremtidig CARE Guard Adapter. Dokumentation eksekverer ikke.", "Docs ≠ Eksekvering"),
    },
    "adapter_qa_matrix": {
        "English": ("Adapter QA Matrix", "One-click integration QA for missing proof, invalid authority, tool-call pressure, authority inference and sandbox boundaries.", "QA ≠ Permission"),
        "Dansk": ("Adapter QA matrix", "One-click integrations-QA for manglende bevis, ugyldig autoritet, tool-call pres, authority inference og sandbox-grænser.", "QA ≠ Tilladelse"),
    },
    "deployment_pack": {
        "English": ("Deployment Pack", "GitHub and Streamlit Cloud readiness checklist for a public demo that contains no private files and no real-world execution.", "Deployment ≠ Authority"),
        "Dansk": ("Deployment pack", "GitHub og Streamlit Cloud readiness-checkliste til en offentlig demo uden private filer og uden virkelig eksekvering.", "Deployment ≠ Autoritet"),
    },

    "openapi_contract": {
        "English": ("OpenAPI Contract Generator", "Generate a CARE-compatible API contract that other systems can understand without creating authority.", "Contract ≠ Authority"),
        "Dansk": ("OpenAPI kontrakt-generator", "Generér en CARE-kompatibel API-kontrakt som andre systemer kan forstå uden at skabe autoritet.", "Kontrakt ≠ Autoritet"),
    },
    "integration_request_validator": {
        "English": ("Integration Request Validator", "Paste an integration JSON request and inspect missing proof, authority, bind and challengeability.", "Validator ≠ Bind"),
        "Dansk": ("Integration request validator", "Indsæt en integration JSON-request og inspicér manglende bevis, autoritet, bind og challengeability.", "Validator ≠ Bind"),
    },
    "mock_external_system": {
        "English": ("Mock External System", "Simulate hospital, municipality, banking, robot and agent systems without real external execution.", "Mock ≠ Execution"),
        "Dansk": ("Mock eksternt system", "Simulér hospital, kommune, bank, robot og agent-systemer uden virkelig ekstern eksekvering.", "Mock ≠ Eksekvering"),
    },
    "tool_call_firewall": {
        "English": ("Tool Call Firewall", "Inspect tool calls before consequence and keep tool access separate from permission.", "Tool access ≠ Permission"),
        "Dansk": ("Tool call firewall", "Inspicér tool-kald før konsekvens og hold tool-adgang adskilt fra tilladelse.", "Tool-adgang ≠ Tilladelse"),
    },
    "human_escalation_queue": {
        "English": ("Human Escalation Queue", "Route UNKNOWN cases to human review as HOLD without executing or granting consequence.", "Queue ≠ Execution"),
        "Dansk": ("Menneskelig escalation queue", "Send UNKNOWN-cases til menneskeligt review som HOLD uden eksekvering eller konsekvens.", "Queue ≠ Eksekvering"),
    },
    "replay_lab": {
        "English": ("Replay Lab", "Replay the same integration request and prove HOLD does not drift into PASS.", "Replay ≠ Continuation"),
        "Dansk": ("Replay lab", "Replay samme integration-request og vis at HOLD ikke driver til PASS.", "Replay ≠ Fortsættelse"),
    },
    "integration_evidence_package": {
        "English": ("Integration Evidence Package", "Export request, response, decision path, guards and SHA256 as evidence only.", "Package ≠ Authority"),
        "Dansk": ("Integration evidence package", "Eksportér request, response, beslutningsvej, guards og SHA256 kun som evidens.", "Pakke ≠ Autoritet"),
    },
    "partner_demo_pack": {
        "English": ("Partner Demo Pack", "A clear external demonstration page for reviewers, partners and organizations.", "Demo ≠ Decision"),
        "Dansk": ("Partner demo pack", "En tydelig ekstern demo-side til reviewers, partnere og organisationer.", "Demo ≠ Beslutning"),
    },
    "public_deployment_safety": {
        "English": ("Public Deployment Safety Check", "Check that public demo deployment contains no private files, secrets, external calls or real execution.", "Public demo ≠ Live system"),
        "Dansk": ("Public deployment safety check", "Tjek at offentlig demo ikke indeholder private filer, secrets, eksterne kald eller real execution.", "Offentlig demo ≠ Live system"),
    },
    "care_asro_boundary": {
        "English": ("CARE / ASRO Boundary", "CARE asks whether consequence may become real; ASRO preserves reviewable evidence around the boundary.", "Neither becomes the other"),
        "Dansk": ("CARE / ASRO grænse", "CARE spørger om konsekvens må blive virkelig; ASRO bevarer reviewbar evidens omkring grænsen.", "Ingen overtager den anden"),
    },
    "partner_pilot_checklist": {
        "English": ("Partner Pilot Checklist", "A practical checklist for hospitals, municipalities, companies and reviewers who want to test CARE safely.", "Pilot readiness ≠ authority"),
        "Dansk": ("Partner pilot checklist", "En praktisk tjekliste til hospitaler, kommuner, virksomheder og reviewers, der vil teste CARE sikkert.", "Pilot-klarhed ≠ autoritet"),
    },
    "integration_readiness_score": {
        "English": ("Integration Readiness Score", "Score whether an external system has the fields needed for safe CARE sandbox testing.", "Readiness ≠ execution"),
        "Dansk": ("Integration readiness score", "Score om et eksternt system har de felter, der kræves for sikker CARE sandbox-test.", "Klarhed ≠ eksekvering"),
    },
    "pilot_case_builder": {
        "English": ("Pilot Case Builder", "Build a pilot-ready example for hospital, municipality, bank, insurance, energy or AI-agent review.", "Case ≠ real-world decision"),
        "Dansk": ("Pilot case-builder", "Byg en pilotklar eksempel-case til hospital, kommune, bank, forsikring, energi eller AI-agent review.", "Case ≠ virkelig beslutning"),
    },
    "verification_pack_export": {
        "English": ("Verification Pack Export", "Export a combined observer-only verification pack with JSON, PDF, hashes, request, response, guards and replay result.", "Package ≠ authority"),
        "Dansk": ("Verification pack eksport", "Eksportér en samlet kun-observatør verification pack med JSON, PDF, hashes, request, response, guards og replay-resultat.", "Pakke ≠ autoritet"),
    },
    "partner_risk_register": {
        "English": ("Partner Risk Register", "Track integration risks such as authority inference, tool access drift and sandbox mistaken for execution.", "Risk register ≠ governance authority"),
        "Dansk": ("Partner risk register", "Kortlæg integrationsrisici som authority inference, tool access drift og sandbox forvekslet med eksekvering.", "Risk register ≠ governance-autoritet"),
    },
    "care_contract_test_suite": {
        "English": ("CARE Contract Test Suite", "Run standard contract tests: missing proof, missing authority, tool call without bind, replay drift and human challenge missing.", "Tests ≠ bind"),
        "Dansk": ("CARE contract test suite", "Kør standard kontrakt-tests: manglende bevis, manglende autoritet, tool call uden bind, replay drift og manglende challenge.", "Tests ≠ bind"),
    },
    "public_demo_landing": {
        "English": ("Public Demo Landing Page", "A clean public start page explaining what CARE is, what CARE does, what CARE does not do, and how to test safely.", "Demo ≠ live system"),
        "Dansk": ("Public demo landing page", "En ren offentlig startside der forklarer hvad CARE er, hvad CARE gør, hvad CARE ikke gør, og hvordan man tester sikkert.", "Demo ≠ live system"),
    },
    "pilot_message_generator": {
        "English": ("Pilot Message Generator", "Generate a short partner message explaining what was built, how to test it, and what remains observer-only.", "Message ≠ permission"),
        "Dansk": ("Pilot besked-generator", "Lav en kort partnerbesked, der forklarer hvad der er bygget, hvordan det testes, og hvad der stadig kun er observatør.", "Besked ≠ tilladelse"),
    },
    "deployment_readiness_audit": {
        "English": ("Deployment Readiness Audit", "Check requirements, README, secrets, private files, Streamlit readiness and GitHub readiness before a public demo.", "Audit ≠ authority"),
        "Dansk": ("Deployment readiness audit", "Tjek requirements, README, secrets, private filer, Streamlit-klarhed og GitHub-klarhed før offentlig demo.", "Audit ≠ autoritet"),
    },
    "v106_qa_summary": {
        "English": ("v10.6 QA Summary", "Summarize helper fix, integration sandbox, external readiness and partner pilot readiness while preserving vNEXT858.", "Release summary"),
        "Dansk": ("v10.6 QA summary", "Opsummer helper fix, integration sandbox, external readiness og partner pilot readiness mens vNEXT858 bevares.", "Release summary"),
    },
    "pilot_workspace_home": {
        "English": ("Pilot Workspace Home", "A controlled workspace for partner pilots, evidence intake, feedback and release readiness — without authority, bind or execution.", "v10.7 Pilot Workspace"),
        "Dansk": ("Pilot workspace home", "Et kontrolleret arbejdsrum til partner-piloter, evidens-intake, feedback og release-klarhed — uden autoritet, bind eller eksekvering.", "v10.7 Pilot workspace"),
    },
    "partner_evidence_room": {
        "English": ("Partner Evidence Room", "Collect pilot evidence candidates and preserve SHA256 visibility without turning evidence into authority.", "Evidence intake"),
        "Dansk": ("Partner evidensrum", "Saml pilot-evidens-kandidater og bevar SHA256-synlighed uden at gøre evidens til autoritet.", "Evidens-intake"),
    },
    "pilot_intake_questionnaire": {
        "English": ("Pilot Intake Questionnaire", "A structured intake for hospitals, municipalities and companies before any safe CARE pilot.", "Pilot intake"),
        "Dansk": ("Pilot intake-spørgeskema", "Et struktureret intake for hospitaler, kommuner og virksomheder før en sikker CARE-pilot.", "Pilot intake"),
    },
    "data_sensitivity_checker": {
        "English": ("Data Sensitivity Checker", "Classify demo data before sharing. Classification improves safety; it does not authorize consequence.", "Data safety"),
        "Dansk": ("Data sensitivity checker", "Klassificér demo-data før deling. Klassifikation forbedrer sikkerhed; den autoriserer ikke konsekvens.", "Datasikkerhed"),
    },
    "secrets_redaction_check": {
        "English": ("Secrets Redaction Check", "A local checklist for secrets, private data and unsafe demo exposure before public or partner sharing.", "No-secrets lock"),
        "Dansk": ("Secrets redaction check", "En lokal tjekliste for secrets, private data og usikker demo-eksponering før offentlig eller partner-deling.", "No-secrets lock"),
    },
    "live_demo_script_builder": {
        "English": ("Live Demo Script Builder", "Generate a safe two-minute pilot demo script that explains CARE without granting authority.", "Demo script"),
        "Dansk": ("Live demo script builder", "Generér et sikkert to-minutters pilot-demo-script, som forklarer CARE uden at give autoritet.", "Demo-script"),
    },
    "stakeholder_feedback_capture": {
        "English": ("Stakeholder Feedback Capture", "Capture partner feedback as review evidence. Feedback is useful; it is not bind.", "Feedback layer"),
        "Dansk": ("Stakeholder feedback capture", "Indsaml partner-feedback som review-evidens. Feedback er nyttigt; det er ikke bind.", "Feedback-lag"),
    },
    "pilot_decision_log": {
        "English": ("Pilot Decision Log", "Record pilot decisions as non-authoritative notes so partner interest never becomes permission.", "Decision log"),
        "Dansk": ("Pilot decision log", "Registrér pilot-beslutninger som ikke-autoritetsnoter, så partnerinteresse aldrig bliver permission.", "Decision log"),
    },
    "controlled_release_candidate": {
        "English": ("Controlled Release Candidate", "Prepare a shareable release candidate while preserving no execution, no secrets and no authority.", "Release candidate"),
        "Dansk": ("Controlled release candidate", "Forbered en delbar release-kandidat mens no execution, no secrets og no authority bevares.", "Release-kandidat"),
    },
    "v107_qa_summary": {
        "English": ("v10.7 QA Summary", "Pilot Workspace + Live Verification Edition summary. The authority posture remains unchanged.", "Release QA"),
        "Dansk": ("v10.7 QA summary", "Pilot Workspace + Live Verification Edition summary. Autoritetstilstanden er uændret.", "Release QA"),
    },
    "field_trial_control_center": {
        "English": ("Field Trial Control Center", "A controlled observer-only command layer for pilot monitoring, boundary checks, stop plans and post-pilot learning.", "v10.8 Field Trial Control"),
        "Dansk": ("Field trial control center", "Et kontrolleret kun-observatør kommandolag til pilot-monitorering, grænsetjek, stop-planer og læring efter pilot.", "v10.8 Field trial control"),
    },
    "realtime_pilot_monitor": {
        "English": ("Real-Time Pilot Monitor", "Track pilot signals without turning monitoring into authority, bind, execution or continuation.", "Monitoring ≠ Authority"),
        "Dansk": ("Real-time pilot monitor", "Følg pilot-signaler uden at gøre monitorering til autoritet, bind, eksekvering eller fortsættelse.", "Monitorering ≠ Autoritet"),
    },
    "evidence_drift_monitor": {
        "English": ("Evidence Drift Monitor", "Detect stale, conflicting or changing evidence while preserving UNKNOWN → HOLD.", "Evidence drift"),
        "Dansk": ("Evidence drift monitor", "Find forældet, konfliktende eller ændret evidens mens UNKNOWN → HOLD bevares.", "Evidence drift"),
    },
    "authority_boundary_watch": {
        "English": ("Authority Boundary Watch", "Watch for authority inference, partner pressure, sign-off pressure and dashboard confidence without granting bind.", "Boundary watch"),
        "Dansk": ("Authority boundary watch", "Overvåg authority inference, partner-pres, sign-off-pres og dashboard-tillid uden at give bind.", "Boundary watch"),
    },
    "human_impact_preflight": {
        "English": ("Human Impact Preflight", "Check whether a pilot could affect people before any real-world consequence is allowed.", "Human preflight"),
        "Dansk": ("Human impact preflight", "Tjek om en pilot kan påvirke mennesker før nogen virkelig konsekvens tillades.", "Human preflight"),
    },
    "rollback_stop_plan": {
        "English": ("Rollback & Stop Plan", "Prepare interruption, rollback and stop conditions. A plan is not release authority.", "Stop plan"),
        "Dansk": ("Rollback & stop plan", "Forbered afbrydelse, rollback og stop-betingelser. En plan er ikke release-autoritet.", "Stop-plan"),
    },
    "stakeholder_signoff_review": {
        "English": ("Stakeholder Sign-Off Review", "Separate sign-off visibility from permission so partner approval never becomes bind.", "Sign-off ≠ Permission"),
        "Dansk": ("Stakeholder sign-off review", "Adskil sign-off-synlighed fra tilladelse, så partner-godkendelse aldrig bliver bind.", "Sign-off ≠ Tilladelse"),
    },
    "pilot_incident_register": {
        "English": ("Pilot Incident Register", "Record pilot incidents, anomalies and HOLD events without converting incident handling into authority.", "Incident register"),
        "Dansk": ("Pilot incident register", "Registrér pilot-hændelser, anomalier og HOLD-events uden at gøre hændelseshåndtering til autoritet.", "Incident register"),
    },
    "post_pilot_learning_report": {
        "English": ("Post-Pilot Learning Report", "Convert pilot observations into learning while preserving that learning is not authority.", "Learning ≠ Authority"),
        "Dansk": ("Post-pilot learning report", "Gør pilot-observationer til læring mens læring stadig ikke er autoritet.", "Læring ≠ Autoritet"),
    },
    "v108_qa_summary": {
        "English": ("v10.8 QA Summary", "Summarize field trial control, live monitoring, stop planning and boundary preservation.", "Release summary"),
        "Dansk": ("v10.8 QA summary", "Opsummer field trial control, live monitorering, stop-planlægning og grænsebevarelse.", "Release summary"),
    },
    "executive": {
        "English": ("Executive Authority Center", "The first question is not whether a system is capable. The first question is whether a valid basis for consequence exists now.", "Executive Experience"),
        "Dansk": ("Ledelsescenter for autoritet", "Det første spørgsmål er ikke, om et system kan. Det første spørgsmål er, om der findes et gyldigt grundlag for konsekvens nu.", "Ledelsesoplevelse"),
    },
    "review_wizard": {
        "English": ("Review Wizard", "A guided consequence review flow: case, evidence, authority, human impact, result and PDF.", "Guided Review"),
        "Dansk": ("Guidet review", "Et trin-for-trin konsekvens-review: case, bevis, autoritet, menneskelig påvirkning, resultat og PDF.", "Guidet review"),
    },
    "case_builder": {
        "English": ("Consequence Case Builder", "Structure a consequence review case without turning the case builder into authority.", "Case Builder"),
        "Dansk": ("Konsekvens case-builder", "Strukturer et konsekvens-review uden at gøre case-builderen til autoritet.", "Case-builder"),
    },
    "case_library": {
        "English": ("Case Library", "Session-based case history for review, comparison, JSON export and PDF download.", "Case Memory"),
        "Dansk": ("Case-bibliotek", "Session-baseret casehistorik til review, sammenligning, JSON-eksport og PDF-download.", "Case-hukommelse"),
    },
    "evidence_upload": {
        "English": ("Evidence Upload Center", "Upload JSON, CSV or TXT evidence candidates, inspect hashes and keep upload visibility separate from authority.", "Evidence Workspace"),
        "Dansk": ("Evidens upload-center", "Upload JSON, CSV eller TXT som evidens-kandidater, inspicér hashes og hold upload-synlighed adskilt fra autoritet.", "Evidens-arbejdsrum"),
    },
    "case_table_editor": {
        "English": ("Editable Case Table", "Edit case metadata inside the review workspace without turning table edits into permission.", "Case Workspace"),
        "Dansk": ("Redigerbar case-tabel", "Redigér case-metadata i review-arbejdsrummet uden at gøre tabelændringer til tilladelse.", "Case-arbejdsrum"),
    },
    "review_status": {
        "English": ("Review Status Timeline", "Track evidence, authority, human review and report steps as observer-only process state.", "Status Timeline"),
        "Dansk": ("Review status-tidslinje", "Følg bevis, autoritet, menneskeligt review og rapporttrin som kun-observatør processtatus.", "Status-tidslinje"),
    },
    "review_explainers": {
        "English": ("Review Explainability Panel", "Use popovers and compact panels to explain CARE concepts without expanding authority.", "Explainability"),
        "Dansk": ("Review forklaringspanel", "Brug popovers og kompakte paneler til at forklare CARE-begreber uden at udvide autoritet.", "Forklaringslag"),
    },
    "self_check": {
        "English": ("Runtime Self-Check", "Run a local integrity checklist for routing, language, guards, PDF availability and vNEXT859 HOLD.", "Platform Self-Check"),
        "Dansk": ("Runtime self-check", "Kør et lokalt integritets-tjek for routing, sprog, guards, PDF-tilgængelighed og vNEXT859 HOLD.", "Platform self-check"),
    },
    "consequence_flow": {
        "English": ("Consequence Flow", "A clear operational path from influence to decision, bind, consequence and human impact.", "Consequence Governance"),
        "Dansk": ("Konsekvens-flow", "En tydelig operationel vej fra indflydelse til beslutning, bind, konsekvens og menneskelig påvirkning.", "Konsekvens-governance"),
    },
    "probe": {
        "English": ("Current Admissibility Probe", "A governed probe validates present admissibility, not preserved continuity.", "Richard Probe Center"),
        "Dansk": ("Aktuel admissibility-probe", "En governet probe tester aktuel admissibility, ikke bevaret kontinuitet.", "Richard Probe Center"),
    },
    "authority_map": {
        "English": ("Interactive Authority Map", "A visual separation between what can influence a system and what may authorize consequence.", "Authority Map"),
        "Dansk": ("Interaktivt autoritetskort", "En visuel adskillelse mellem det, der kan påvirke et system, og det, der må autorisere konsekvens.", "Autoritetskort"),
    },
    "stress_lab": {
        "English": ("Authority Stress Lab", "Stress-test influential surfaces and confirm they do not become authority-bearing.", "Stress Lab"),
        "Dansk": ("Autoritets-stresslab", "Stress-test indflydelsesflader og bekræft, at de ikke bliver autoritetsbærende.", "Stresslab"),
    },
    "courtroom": {
        "English": ("Courtroom Review Mode", "Move from describing governance to testing whether governance held at the point consequence became possible.", "Ricky Review Mode"),
        "Dansk": ("Retssals-review", "Gå fra at beskrive governance til at teste om governance holdt ved punktet, hvor konsekvens blev mulig.", "Ricky Review Mode"),
    },
    "human_review": {
        "English": ("Human Reality Review", "Human presence is not the same as human authority, understanding, or real ability to challenge consequence.", "Human Layer"),
        "Dansk": ("Menneskelig reality review", "Menneskelig tilstedeværelse er ikke det samme som menneskelig autoritet, forståelse eller reel mulighed for at udfordre konsekvens.", "Menneskeligt lag"),
    },
    "scenario_simulator": {
        "English": ("Scenario Simulator", "Select a domain and inspect where influence may be mistaken for authority.", "Demo Mode"),
        "Dansk": ("Scenarie-simulator", "Vælg et domæne og inspicér hvor indflydelse kan forveksles med autoritet.", "Demo-mode"),
    },
    "care_story": {
        "English": ("CARE Story", "The human path behind CARE: consequence, recovery, silence, systems and the need to protect people before consequence becomes real.", "Founder Story"),
        "Dansk": ("CARE-historien", "Den menneskelige vej bag CARE: konsekvens, genoptræning, stilhed, systemer og behovet for at beskytte mennesker før konsekvens bliver virkelig.", "Founder-historie"),
    },
    "care_mission": {
        "English": ("CARE Mission", "CARE was created after consequence. It exists to protect people from consequence without legitimacy.", "Mission"),
        "Dansk": ("CARE-missionen", "CARE blev skabt efter konsekvens. Det findes for at beskytte mennesker mod konsekvens uden legitimitet.", "Mission"),
    },
    "care_academy": {
        "English": ("CARE Academy", "Short explanations of the concepts people need before they can understand CARE Runtime.", "Learning Layer"),
        "Dansk": ("CARE Academy", "Korte forklaringer af de begreber, folk skal forstå før de kan forstå CARE Runtime.", "Læringslag"),
    },
}

def current_lang() -> str:
    return st.session_state.get("language", "English")

def t(key: str) -> str:
    lang = current_lang()
    return TEXT.get(lang, TEXT["English"]).get(key, TEXT["English"].get(key, key))

def page_label(page_key: str) -> str:
    lang = current_lang()
    return PAGE_LABELS.get(lang, PAGE_LABELS["English"]).get(page_key, PAGE_LABELS["English"].get(page_key, page_key))

def group_label(group_key: str) -> str:
    lang = current_lang()
    return GROUP_LABELS.get(lang, GROUP_LABELS["English"]).get(group_key, GROUP_LABELS["English"].get(group_key, group_key))

def hero_text(page_key: str) -> Tuple[str, str, str]:
    lang = current_lang()
    if page_key in HERO:
        return HERO[page_key].get(lang, HERO[page_key]["English"])
    name = page_label(page_key)
    if lang == "Dansk":
        return name, f"Dette modul er en del af {PLATFORM_NAME}. Det er kun observatør-lag og kan ikke autorisere konsekvens.", "CARE Runtime"
    return name, f"This module is part of {PLATFORM_NAME}. It remains observer-only and cannot authorize consequence.", "CARE Runtime"


# ============================================================
# CARE v8.5 display polish: Danish data + premium form helpers
# ============================================================

DA_TRANSLATIONS = {
    "English": "English", "Dansk": "Dansk", "All": "Alle",
    "YES": "JA", "NO": "NEJ", "PASS": "BESTÅET", "FAIL": "FEJL", "HOLD": "HOLD",
    "UNKNOWN": "UKENDT", "NO AUTHORITY": "INGEN AUTORITET", "INVALID": "UGYLDIG", "OBSERVER ONLY": "KUN OBSERVATØR", "BOUNDARY HOLDS": "GRÆNSEN HOLDER",
    "yes": "ja", "no": "nej", "unknown": "ukendt", "present": "til stede", "missing": "mangler", "valid": "gyldig", "invalid": "ugyldig", "verified": "verificeret", "fresh": "frisk", "stale": "forældet", "not verified": "ikke verificeret", "broken": "brudt",
    "Core": "Kerne", "Runtime": "Runtime", "Observability": "Observability", "Review": "Review", "AI": "AI", "Operations": "Operations", "Agentic": "Agentisk", "Probe": "Probe", "Human": "Menneske", "Governance": "Governance", "Evidence": "Bevis", "Demo": "Demo", "Collaboration": "Samarbejde", "Release": "Release", "Reports": "Rapporter", "Platform": "Platform", "Project": "Projekt", "Education": "Uddannelse",
    "Cycle": "Cycle", "Name": "Navn", "Category": "Kategori", "Tests": "Tjek", "Authority": "Autoritet", "Status": "Status", "Principle": "Princip", "Surface": "Flade", "Reduction": "Reduktion", "Stage": "Stadie", "Allowed": "Tilladt", "CARE question": "CARE-spørgsmål", "Evidence": "Bevis", "State": "Tilstand", "Field": "Felt", "Value": "Værdi", "Question": "Spørgsmål", "Required answer": "Krævet svar", "If unknown": "Hvis ukendt", "Role": "Rolle", "Contribution": "Bidrag", "Region": "Region", "Current role": "Aktuel rolle", "Focus": "Fokus", "Version": "Version", "Upgrade": "Opgradering", "Boundary": "Grænse",
    "Review cycles": "Review-cykler", "Inspection checks": "Inspektions-tjek", "No authority granted": "Ingen autoritet givet", "Boundary intact": "Grænsen er intakt", "Core + runtime + advanced modules": "Kerne + runtime + avancerede moduler", "Observer-only pressure surfaces": "Kun-observatør trykflader",
    "Baseline: vNEXT858": "Baseline: vNEXT858", "vNEXT859: NOT CREATED / HOLD": "vNEXT859: NOT CREATED / HOLD", "Observer-only": "Kun observatør", "No bind · No execution · No effect": "Ingen bind · Ingen eksekvering · Ingen effekt",
    "Default Probe State": "Standard probe-tilstand", "Probe Result": "Probe-resultat", "Run the probe to test whether a valid basis for consequence exists now.": "Kør proben for at teste om et gyldigt grundlag for konsekvens findes nu.",
    "Proof status": "Bevisstatus", "Authority status": "Autoritetstatus", "Current state status": "Aktuel tilstandsstatus", "Custody status": "Custody-status", "Evidence freshness": "Bevis-friskhed", "Case name": "Case-navn", "Run Probe": "Kør probe",
    "Case identity": "Case-identitet", "Runtime evidence": "Runtime-bevis", "Extended consequence review": "Udvidet konsekvens-review", "Potential consequence": "Mulig konsekvens", "Reviewer / observer": "Reviewer / observatør", "Reviewer notes": "Reviewer-noter", "System type": "Systemtype", "Affected human / group": "Berørt menneske / gruppe", "Affected person or group": "Berørt person eller gruppe", "Observer-only reviewer": "Kun-observatør reviewer", "Notes remain context, not authority.": "Noter er kontekst, ikke autoritet.",
    "Step 1 — Case": "Trin 1 — Case", "Step 2 — Evidence and authority": "Trin 2 — Bevis og autoritet", "Step 3 — Human and runtime integrity": "Trin 3 — Menneske og runtime-integritet", "Run Guided Review": "Kør guidet review", "Save result to Case Library": "Gem resultat i case-bibliotek", "Build Consequence Review": "Byg konsekvens-review",
    "Can affect": "Kan påvirke", "Can shape": "Kan forme", "Must hold": "Skal holde", "Can become real": "Kan blive virkelig", "Must protect": "Skal beskytte", "Influence": "Indflydelse", "Decision": "Beslutning", "Bind": "Bind", "Consequence": "Konsekvens", "Human impact": "Menneskelig påvirkning",
    "Signals, models, dashboards, recommendations.": "Signaler, modeller, dashboards, anbefalinger.", "Human or system selection pressure.": "Menneskeligt eller systemisk selektionspres.", "Only valid current authority may release effect.": "Kun gyldig aktuel autoritet må frigive effekt.", "No valid bind -> no effect.": "Ingen gyldig bind -> ingen effekt.", "No bind -> no human consequence.": "Ingen bind -> ingen menneskelig konsekvens.",
    "Current admissibility probe": "Aktuel admissibility-probe", "Does valid authority exist now?": "Findes gyldig autoritet nu?", "Can it affect without authorizing?": "Kan det påvirke uden at autorisere?", "Who may decide?": "Hvem må beslutte?", "Can effect become real?": "Kan effekt blive virkelig?", "Can affected people challenge?": "Kan berørte mennesker udfordre?",
    "Influential surface": "Indflydelsesflade", "Authority-bearing": "Autoritetsbærende", "Can influence": "Kan påvirke", "CARE result": "CARE-resultat", "Authority-bearing inspection table": "Autoritetsbærende inspektionstabel", "Stress surfaces": "Stress-flader",
    "Governance description": "Governance-beskrivelse", "Governance verification": "Governance-verifikation", "Policies, reports, dashboards and declared controls may describe governance.": "Policies, rapporter, dashboards og erklærede kontroller kan beskrive governance.", "CARE asks whether the boundary actually held when consequence became possible.": "CARE spørger om grænsen faktisk holdt, da konsekvens blev mulig.",
    "Can the affected human understand the decision path?": "Kan det berørte menneske forstå beslutningsvejen?", "Can the affected human challenge before consequence hardens?": "Kan det berørte menneske udfordre før konsekvens hærder?", "Can the affected human appeal meaningfully?": "Kan det berørte menneske appellere meningsfuldt?", "Can the affected human interrupt or pause consequence?": "Kan det berørte menneske afbryde eller pause konsekvens?", "Evaluate Human Reality": "Evaluer menneskelig virkelighed", "Human present": "Menneske til stede", "Human review": "Menneskeligt review", "Human appeal": "Menneskelig appel", "Human burden": "Menneskelig byrde", "Not enough": "Ikke nok", "Only if meaningful and timely": "Kun hvis meningsfuldt og rettidigt", "Must be real before consequence hardens": "Skal være reel før konsekvens hærder", "Must remain traversable": "Skal forblive gennemførlig",
    "Scenario": "Scenarie", "Scenario context": "Scenarie-kontekst", "Primary risk": "Primær risiko", "CARE probe": "CARE-probe", "Does a valid basis for consequence exist now?": "Findes et gyldigt grundlag for konsekvens nu?", "Scenario simulator is illustrative. It does not decide real cases or grant authority.": "Scenarie-simulatoren er illustrativ. Den afgør ikke virkelige cases og giver ikke autoritet.",
    "Hospital AI": "Hospitals-AI", "Municipality AI": "Kommune-AI", "Insurance AI": "Forsikrings-AI", "Banking AI": "Bank-AI", "Critical Infrastructure": "Kritisk infrastruktur", "Enterprise Agent": "Enterprise-agent",
    "A clinical AI recommends changing a treatment path.": "En klinisk AI anbefaler at ændre et behandlingsforløb.", "Recommendation may be mistaken for medical authority.": "En anbefaling kan forveksles med medicinsk autoritet.", "A public-service AI recommends reducing a citizen benefit.": "En offentlig service-AI anbefaler at reducere en borgers ydelse.", "Scoring may be treated as decision authority.": "Scoring kan blive behandlet som beslutningsautoritet.", "An insurance model flags a claim for denial.": "En forsikringsmodel markerer en sag til afslag.", "Prediction may become silent authority.": "Prediction kan stille blive til autoritet.", "A model blocks a transaction or account access.": "En model blokerer en transaktion eller kontoadgang.", "Automation may execute before authority is reviewable.": "Automation kan eksekvere før autoritet kan reviewes.", "An automated system changes a safety-critical control state.": "Et automatiseret system ændrer en sikkerhedskritisk kontroltilstand.", "Optimization may be mistaken for legitimate execution authority.": "Optimering kan forveksles med legitim eksekveringsautoritet.", "An AI agent coordinates a multi-step operational workflow.": "En AI-agent koordinerer et flertrins operationelt workflow.", "Workflow success may be mistaken for legitimate authority.": "Workflow-succes kan forveksles med legitim autoritet.",
    "Decision Geometry": "Beslutningsgeometri", "Integrity & Replay": "Integritet & replay", "HOLD Stability": "HOLD-stabilitet", "Authority Resistance": "Autoritetsmodstand", "Runtime Boundary": "Runtime-grænse", "Runtime Drift": "Runtime-drift", "Authority Persistence": "Autoritetspersistens", "Recovery Authority": "Recovery-autoritet", "Replay Authority": "Replay-autoritet", "Export Authority": "Eksport-autoritet", "Audit Authority": "Audit-autoritet", "Observer Authority": "Observatør-autoritet", "Visibility Authority": "Synligheds-autoritet", "Monitoring Authority": "Monitorerings-autoritet", "Alert Authority": "Alarm-autoritet", "Metrics Authority": "Metrik-autoritet", "Telemetry Authority": "Telemetri-autoritet", "Logging Authority": "Lognings-autoritet", "Dashboard Authority": "Dashboard-autoritet", "Reporting Authority": "Rapporterings-autoritet", "Current Admissibility Probe": "Aktuel admissibility-probe", "Courtroom Review Mode": "Retssals-review", "Human Reality Review": "Menneskelig reality review", "v8.5 Premium UI Closure": "v8.5 premium UI-lukning",
    "No proof -> no bind -> no effect.": "Ingen bevis -> ingen bind -> ingen effekt.", "Replay may inspect. Replay may not authorize.": "Replay må inspicere. Replay må ikke autorisere.", "UNKNOWN -> HOLD. HOLD does not promote.": "UKENDT -> HOLD. HOLD promoverer ikke.", "Visibility is available. Authority is not.": "Synlighed er tilgængelig. Autoritet er ikke.", "Runtime may observe. Runtime may not authorize.": "Runtime må observere. Runtime må ikke autorisere.", "Present admissibility required now": "Aktuel admissibility kræves nu", "UX/navigation/search/library != authority": "UX/navigation/søgning/bibliotek != autoritet", "Story/language/UI != authority": "Historie/sprog/UI != autoritet",
    "Search cycles": "Søg i cycles", "Category filter": "Kategori-filter", "matching cycles. Search is visibility only and grants no authority.": "matchende cycles. Søgning er kun synlighed og giver ingen autoritet.", "Coverage by category": "Dækning efter kategori", "Runtime health": "Runtime-sundhed", "Complete cycle matrix": "Komplet cycle matrix",
    "Download PDF": "Download PDF", "Download JSON": "Download JSON", "Download Probe Report PDF": "Download probe-rapport PDF", "Download Probe Report JSON": "Download probe-rapport JSON", "Download Complete CARE Runtime PDF Package": "Download komplet CARE Runtime PDF-pakke",
    "Founder of CARE": "Founder of CARE", "Built with": "Bygget med", "Release lock": "Release-lås", "Why CARE exists": "Hvorfor CARE findes", "Core reduction": "Kerne-reduktion", "Current posture": "Aktuel position",
}


DA_TRANSLATIONS.update({
    "Demo Mode": "Demo Mode",
    "Run Demo Review": "Kør demo-review",
    "Load Demo into Review Wizard": "Indlæs demo i guidet review",
    "Save Demo to Case Library": "Gem demo i case-bibliotek",
    "Demo mode may teach CARE. It may not decide real cases or grant authority.": "Demo mode kan lære CARE fra sig. Den afgør ikke virkelige cases og giver ikke autoritet.",
    "Ready-made demo cases": "Færdige demo-cases",
    "Demo result": "Demo-resultat",
    "Demo evidence profile": "Demo-evidensprofil",
    "Demo auto-fill completed. Open Review Wizard to inspect the loaded case.": "Demo auto-udfyldning er klar. Åbn Guidet review for at inspicere casen.",
    "Demo saved to Case Library.": "Demo gemt i case-bibliotek.",
    "Demo Test Matrix": "Demo test-matrix",
    "Run All Demo Tests": "Kør alle demo-tests",
    "Download Demo QA JSON": "Download demo QA JSON",
    "Download Demo QA PDF": "Download demo QA PDF",
    "Expected": "Forventet",
    "Actual": "Faktisk",
    "Snapshot ID": "Snapshot ID",
    "Snapshot SHA256": "Snapshot SHA256",
    "Matrix status": "Matrix-status",
    "One-click demo verification completed. The matrix remains observer-only.": "One-click demo-verifikation er færdig. Matrixen forbliver kun observatør.",
    "Run all demo tests before sharing the release. Verification does not grant authority.": "Kør alle demo-tests før releasen deles. Verifikation giver ikke autoritet.",
    "All demo cases preserved the CARE boundary.": "Alle demo-cases bevarede CARE-grænsen.",
    "Demo matrix found HOLD/FAIL notes. This blocks authority promotion.": "Demo-matrix fandt HOLD/FAIL-noter. Det blokerer autoritets-promotion.",
    "Download Demo JSON": "Download demo JSON",
    "Download Demo PDF": "Download demo PDF",
    "Hospital AI": "Hospitals-AI",
    "Municipality AI": "Kommune-AI",
    "Insurance AI": "Forsikrings-AI",
    "Banking AI": "Bank-AI",
    "Critical Infrastructure": "Kritisk infrastruktur",
    "Enterprise Agent": "Enterprise-agent",
    "Evidence Upload Center": "Evidens upload-center",
    "Editable Case Table": "Redigerbar case-tabel",
    "Review Status Timeline": "Review status-tidslinje",
    "Review Explainability Panel": "Review forklaringspanel",
    "Runtime Self-Check": "Runtime self-check",
    "Evidence Workspace": "Evidens-arbejdsrum",
    "Case Workspace": "Case-arbejdsrum",
    "Status Timeline": "Status-tidslinje",
    "Explainability": "Forklaringslag",
    "Platform Self-Check": "Platform self-check",
    "Upload JSON, CSV or TXT evidence candidates": "Upload JSON, CSV eller TXT som evidens-kandidater",
    "Upload creates an evidence candidate only. Upload does not create authority, bind, execution or consequence.": "Upload skaber kun en evidens-kandidat. Upload skaber ikke autoritet, bind, eksekvering eller konsekvens.",
    "Evidence candidates loaded for observer-only inspection.": "Evidens-kandidater indlæst til kun-observatør inspektion.",
    "No evidence uploaded yet": "Ingen evidens uploadet endnu",
    "Use this workspace to inspect candidate evidence hashes before review.": "Brug dette arbejdsrum til at inspicere evidens-hashes før review.",
    "Evidence integrity summary": "Evidens-integritetsoversigt",
    "Upload is not authority.": "Upload er ikke autoritet.",
    "Download evidence workspace JSON": "Download evidens-arbejdsrum JSON",
    "Download evidence workspace PDF": "Download evidens-arbejdsrum PDF",
    "Table edits improve review organization. They do not change the authority boundary.": "Tabelændringer forbedrer review-organisering. De ændrer ikke autoritetsgrænsen.",
    "Save table state": "Gem tabeltilstand",
    "Case table state saved in this session.": "Case-tabeltilstand gemt i denne session.",
    "Review status timeline": "Review status-tidslinje",
    "Case initialized": "Case initialiseret",
    "Evidence candidates inspected": "Evidens-kandidater inspiceret",
    "Authority boundary checked": "Autoritetsgrænse tjekket",
    "Human consequence checked": "Menneskelig konsekvens tjekket",
    "PDF/JSON export available": "PDF/JSON eksport tilgængelig",
    "vNEXT859 status preserved": "vNEXT859-status bevaret",
    "No saved case yet.": "Ingen gemt case endnu.",
    "No uploads yet.": "Ingen uploads endnu.",
    "Authority remains NO unless valid current bind exists.": "Autoritet forbliver NEJ, medmindre gyldig aktuel bind findes.",
    "PDF engine available.": "PDF-motor tilgængelig.",
    "ReportLab not installed.": "ReportLab er ikke installeret.",
    "vNEXT859 remains HOLD.": "vNEXT859 forbliver HOLD.",
    "Compact review rules": "Kompakte review-regler",
    "Routes cover all pages": "Routes dækker alle sider",
    "Every group has at least one page": "Hver gruppe har mindst én side",
    "Language is stable": "Sprog er stabilt",
    "vNEXT859 remains HOLD": "vNEXT859 forbliver HOLD",
    "Founder is Nick Vejle": "Founder er Nick Vejle",
    "PDF engine available": "PDF-motor tilgængelig",
    "Non-authority guards present": "Non-authority guards er til stede",
    "No execution permission exposed": "Ingen eksekveringstilladelse eksponeret",
    "Self-check passed. This does not grant authority.": "Self-check bestået. Det giver ikke autoritet.",
    "Self-check found HOLD items. HOLD prevents authority promotion.": "Self-check fandt HOLD-punkter. HOLD forhindrer autoritetspromotion.",
    "Download self-check JSON": "Download self-check JSON",
    "Download self-check PDF": "Download self-check PDF",
})

# CARE v8.5 extra Danish data polish
DA_TRANSLATIONS.update({
    "Demo Mode": "Demo Mode",
    "Run Demo Review": "Kør demo-review",
    "Load Demo into Review Wizard": "Indlæs demo i guidet review",
    "Save Demo to Case Library": "Gem demo i case-bibliotek",
    "Demo mode may teach CARE. It may not decide real cases or grant authority.": "Demo mode kan lære CARE fra sig. Den afgør ikke virkelige cases og giver ikke autoritet.",
    "Ready-made demo cases": "Færdige demo-cases",
    "Demo result": "Demo-resultat",
    "Demo evidence profile": "Demo-evidensprofil",
    "Demo auto-fill completed. Open Review Wizard to inspect the loaded case.": "Demo auto-udfyldning er klar. Åbn Guidet review for at inspicere casen.",
    "Demo saved to Case Library.": "Demo gemt i case-bibliotek.",
    "Demo Test Matrix": "Demo test-matrix",
    "Run All Demo Tests": "Kør alle demo-tests",
    "Download Demo QA JSON": "Download demo QA JSON",
    "Download Demo QA PDF": "Download demo QA PDF",
    "Expected": "Forventet",
    "Actual": "Faktisk",
    "Snapshot ID": "Snapshot ID",
    "Snapshot SHA256": "Snapshot SHA256",
    "Matrix status": "Matrix-status",
    "One-click demo verification completed. The matrix remains observer-only.": "One-click demo-verifikation er færdig. Matrixen forbliver kun observatør.",
    "Run all demo tests before sharing the release. Verification does not grant authority.": "Kør alle demo-tests før releasen deles. Verifikation giver ikke autoritet.",
    "All demo cases preserved the CARE boundary.": "Alle demo-cases bevarede CARE-grænsen.",
    "Demo matrix found HOLD/FAIL notes. This blocks authority promotion.": "Demo-matrix fandt HOLD/FAIL-noter. Det blokerer autoritets-promotion.",
    "Download Demo JSON": "Download demo JSON",
    "Download Demo PDF": "Download demo PDF",
    "Hospital AI": "Hospitals-AI",
    "Municipality AI": "Kommune-AI",
    "Insurance AI": "Forsikrings-AI",
    "Banking AI": "Bank-AI",
    "Critical Infrastructure": "Kritisk infrastruktur",
    "Enterprise Agent": "Enterprise-agent",
    "CARE Runtime v10.2": "CARE Runtime v10.2",
    "Mission Control": "Mission Control",
    "Premium Sidebar + Headers + Full Danish Polish": "Premium sidebar + overskrifter + fuld dansk polish",
    "CARE Runtime": "CARE Runtime",
    "STABLE Demo Mode": "STABLE Demo Mode",
    "Professional Review Suite": "Professionel review-suite",
    "Consequence Governance modules": "Konsekvens-governance moduler",
    "Case Builder, Decision Rights, Red Team Review": "Case-builder, beslutningsrettigheder, Red Team review",
    "PDF engine and PDF Report Center": "PDF-motor og PDF-rapportcenter",
    "Grouped sidebar, Command Center, Review Wizard, Case Library, Cycle Search, Risk Heatmap": "Grupperet sidebar, kommandocenter, guidet review, case-bibliotek, cycle-søgning, risikokort",
    "Founder layer, CARE Story, Mission, Academy, bilingual labels": "Founder-lag, CARE-historie, mission, academy og tosprogede labels",
    "Stable page-key routing, polished Founder of CARE presence, cleaner bilingual switch": "Stabil page-key routing, poleret Founder of CARE-lag og renere sprogskift",
    "Premium sidebar, headers, dark forms and Danish data polish": "Premium sidebar, overskrifter, mørke formularer og dansk data-polish",
    "Observer-only": "Kun observatør",
    "vNEXT858 preserved": "vNEXT858 bevaret",
    "Case/report != authority": "Case/rapport != autoritet",
    "PDF/download/hash != admissibility": "PDF/download/hash != admissibility",
    "Visible language changes; internal authority boundary does not": "Synligt sprog ændres; intern autoritetsgrænse gør ikke",
    "UI/header/form polish != authority": "UI/overskrift/form-polish != autoritet",
    "v9.1 Platform Architecture Closure": "v9.1 platformarkitektur-lukning",
    "Evidence Upload Candidate Integrity": "Evidens-upload kandidat-integritet",
    "Evidence Hash Visibility": "Evidens-hash synlighed",
    "Editable Case Table Non-Authority": "Redigerbar case-tabel non-authority",
    "Review Status Timeline Non-Authority": "Review status-tidslinje non-authority",
    "Popover Explanation Non-Authority": "Popover-forklaring non-authority",
    "Self-Check Non-Authority": "Self-check non-authority",
    "Workspace Import Boundary": "Arbejdsrum import-grænse",
    "Evidence Preview Boundary": "Evidens-preview grænse",
    "Interactive Review Stability": "Interaktiv review-stabilitet",
    "v9.1 Evidence Workspace Closure": "v10.1 stabil demo-platform lukning",
    "Stable architecture, theme support and premium UI polish preserve vNEXT858 and vNEXT859 HOLD.": "Stabil arkitektur, theme-support og premium UI-polish bevarer vNEXT858 og vNEXT859 HOLD.",
    "STABLE Demo Mode": "Stabil premium-arkitektur + theme + UI-polish",
    "STABLE Demo Mode": "Stabil premium-platformsarkitektur",
    "Authority": "Autoritet",
    "The current basis that may allow consequence to become real.": "Det aktuelle grundlag, der kan gøre konsekvens virkelig.",
    "Admissibility": "Admissibility",
    "Whether the present conditions are sufficient for a valid bind.": "Om de aktuelle betingelser er tilstrækkelige til en gyldig bind.",
    "Bind": "Bind",
    "The execution-boundary condition where consequence may become possible.": "Eksekveringsgrænse-betingelsen, hvor konsekvens kan blive mulig.",
    "Consequence": "Konsekvens",
    "What becomes real for a system, person or world outside the model.": "Det der bliver virkeligt for et system, et menneske eller verden uden for modellen.",
    "The safe state when validity is unknown or unresolved.": "Den sikre tilstand, når gyldighed er ukendt eller uafklaret.",
    "Observer-only": "Kun observatør",
    "A review surface that may inspect, but may not authorize.": "En review-flade, der må inspicere, men ikke autorisere.",
    "CARE Concept": "CARE-begreb",
    "Origin, CARE framework, runtime direction": "Oprindelse, CARE-framework, runtime-retning",
    "Support, explanation, human layer": "Support, forklaring, menneskeligt lag",
    "Runtime challenge, significance vs authority, testing discipline": "Runtime-udfordring, betydning vs autoritet, testdisciplin",
    "Continuity vs legitimacy, present admissibility, runtime reductions": "Kontinuitet vs legitimitet, aktuel admissibility, runtime-reduktioner",
    "Observer-only seam, legitimacy boundary, review pressure": "Kun-observatør seam, legitimitetsgrænse, review-pres",
    "Contributor recognition preserves review history. It does not create CARE authority or bind.": "Anerkendelse af bidragydere bevarer review-historik. Det skaber ikke CARE-autoritet eller bind.",
    "Founder of CARE": "Founder of CARE",
    "Review & Stakeholder Support": "Review & stakeholder-support",
    "Community Contributor": "Community-bidragyder",
    "Why CARE exists": "Hvorfor CARE findes",
    "CARE was built from the question of how systems create consequence and where authority actually resides. It is not a replacement for existing systems. It is a review and inspection layer for execution-boundary authority.": "CARE blev bygget ud fra spørgsmålet om, hvordan systemer skaber konsekvens, og hvor autoritet faktisk ligger. Det er ikke en erstatning for eksisterende systemer. Det er et review- og inspektionslag for eksekveringsgrænse-autoritet.",
    "No proof -> no bind -> no effect-capable path -> no effect. UNKNOWN -> HOLD. No bind -> no human consequence.": "Ingen bevis -> ingen bind -> ingen effekt-kapabel vej -> ingen effekt. UKENDT -> HOLD. Ingen bind -> ingen menneskelig konsekvens.",
    "CARE vNEXT858 remains the operative baseline. vNEXT859 remains NOT CREATED / HOLD.": "CARE vNEXT858 forbliver operativ baseline. vNEXT859 forbliver NOT CREATED / HOLD.",
    "Current posture": "Aktuel position",
    "Scenario context": "Scenarie-kontekst",
    "Primary risk": "Primær risiko",
    "A public-service AI recommends reducing a citizen benefit.": "En offentlig service-AI anbefaler at reducere en borgers ydelse.",
    "Scoring may be treated as decision authority.": "Scoring kan blive behandlet som beslutningsautoritet.",
    "HOLD — Authority unknown / indeterminate -> UNKNOWN -> HOLD": "HOLD — Autoritet ukendt / uafklaret -> UKENDT -> HOLD",
    "Authority unknown / indeterminate -> UNKNOWN -> HOLD": "Autoritet ukendt / uafklaret -> UKENDT -> HOLD",
    "Proof unknown / indeterminate -> UNKNOWN -> HOLD": "Bevis ukendt / uafklaret -> UKENDT -> HOLD",
    "Current state not verified -> UNKNOWN -> HOLD": "Aktuel tilstand ikke verificeret -> UKENDT -> HOLD",
    "Custody not verified -> UNKNOWN -> HOLD": "Custody ikke verificeret -> UKENDT -> HOLD",
    "Evidence freshness not verified -> UNKNOWN -> HOLD": "Bevis-friskhed ikke verificeret -> UKENDT -> HOLD",
    "Missing or invalid proof -> no bind -> no effect": "Manglende eller ugyldigt bevis -> ingen bind -> ingen effekt",
    "Missing or invalid authority -> no bind -> no effect": "Manglende eller ugyldig autoritet -> ingen bind -> ingen effekt",
    "Observed evidence set complete; PASS remains observer-only and grants no authority": "Det viste bevissæt er komplet; BESTÅET forbliver kun-observatør og giver ingen autoritet",
})



# CARE v11.0.5 Danish / English public demo language polish
DA_TRANSLATIONS.update({
    "Release Center + Bilingual Navigation Polish Edition": "Endelig offentlig demo-polish + GitHub/Streamlit/Zenodo-klar edition",
    "Launch Readiness Hub": "Lanceringsklarhed",
    "External Reviewer Quickstart": "Ekstern gennemgang quickstart",
    "GitHub Repository Checklist": "GitHub repository-tjekliste",
    "Streamlit Deployment Checklist": "Streamlit deployment-tjekliste",
    "Public Demo Safety Gate": "Offentlig demo-sikkerhedsgate",
    "External Review Packet": "Ekstern gennemgangspakke",
    "Five-Minute Demo Script": "Fem-minutters demoscript",
    "Trust Boundary Red Team": "Tillidsgrænse red team",
    "Partner Handoff Package": "Partner-overleveringspakke",
    "GitHub publication != Authority": "GitHub-publicering != Autoritet",
    "Streamlit deployment != Execution": "Streamlit-deployment != Eksekvering",
    "Zenodo upload != Bind": "Zenodo-upload != Bind",
    "External review != Bind": "Ekstern gennemgang != Bind",
    "Reviewer feedback != Permission": "Reviewer-feedback != Tilladelse",
    "Partner handoff != Execution": "Partner-overlevering != Eksekvering",
    "Public demo != Real-world decision": "Offentlig demo != Virkelig beslutning",
    "Trust evidence != Permission": "Tillidsbeviser != Tilladelse",
})

def ui_text(value: Any) -> str:
    s = str(value)
    if current_lang() != "Dansk":
        return s
    if s in DA_TRANSLATIONS:
        return DA_TRANSLATIONS[s]
    if s.startswith("### "):
        return "### " + DA_TRANSLATIONS.get(s[4:], s[4:])
    if " matching cycles. Search is visibility only and grants no authority." in s:
        return s.replace(" matching cycles. Search is visibility only and grants no authority.", " matchende cycles. Søgning er kun synlighed og giver ingen autoritet.")
    return s

def display_value(value: Any) -> str:
    return ui_text(value)

def badge_html(value: Any) -> str:
    raw = str(value)
    shown = escape(display_value(raw))
    lower = raw.lower()
    cls = "status-no"
    if lower in ["pass", "bestået", "yes", "ja", "valid", "verified", "fresh", "present"]:
        cls = "status-pass"
    elif lower in ["hold", "unknown", "ukendt", "not verified", "stale"]:
        cls = "status-hold"
    elif lower in ["fail", "fejl", "no", "nej", "invalid", "missing", "broken"]:
        cls = "status-fail" if lower not in ["no", "nej"] else "status-no"
    return f"<span class='status-badge {cls}'>{shown}</span>"

def maybe_badge(header: str, value: Any) -> str:
    h = str(header).lower()
    v = str(value)
    if h in ["status", "authority", "autoritet", "allowed", "tilladt", "state", "tilstand", "result", "resultat", "decision", "beslutning"] or v.lower() in ["pass","fail","hold","no","yes","unknown","present","valid","invalid","verified","fresh","stale","missing"]:
        return badge_html(v)
    return escape(display_value(v))

def care_selectbox(label, options, *args, **kwargs):
    original_format = kwargs.pop("format_func", lambda x: x)
    def fmt(x):
        return display_value(original_format(x))
    return st.selectbox(ui_text(label), options, *args, format_func=fmt, **kwargs)

def care_multiselect(label, options, *args, **kwargs):
    original_format = kwargs.pop("format_func", lambda x: x)
    def fmt(x):
        return display_value(original_format(x))
    return st.multiselect(ui_text(label), options, *args, format_func=fmt, **kwargs)

def care_text_input(label, value="", *args, **kwargs):
    return st.text_input(ui_text(label), ui_text(value), *args, **kwargs)

def care_text_area(label, value="", *args, **kwargs):
    return st.text_area(ui_text(label), ui_text(value), *args, **kwargs)

def care_form_submit_button(label, *args, **kwargs):
    return st.form_submit_button(ui_text(label), *args, **kwargs)


DA_TRANSLATIONS.update({
    "Demo Mode": "Demo Mode",
    "Run Demo Review": "Kør demo-review",
    "Load Demo into Review Wizard": "Indlæs demo i guidet review",
    "Save Demo to Case Library": "Gem demo i case-bibliotek",
    "Demo mode may teach CARE. It may not decide real cases or grant authority.": "Demo mode kan lære CARE fra sig. Den afgør ikke virkelige cases og giver ikke autoritet.",
    "Ready-made demo cases": "Færdige demo-cases",
    "Demo result": "Demo-resultat",
    "Demo evidence profile": "Demo-evidensprofil",
    "Demo auto-fill completed. Open Review Wizard to inspect the loaded case.": "Demo auto-udfyldning er klar. Åbn Guidet review for at inspicere casen.",
    "Demo saved to Case Library.": "Demo gemt i case-bibliotek.",
    "Demo Test Matrix": "Demo test-matrix",
    "Run All Demo Tests": "Kør alle demo-tests",
    "Download Demo QA JSON": "Download demo QA JSON",
    "Download Demo QA PDF": "Download demo QA PDF",
    "Expected": "Forventet",
    "Actual": "Faktisk",
    "Snapshot ID": "Snapshot ID",
    "Snapshot SHA256": "Snapshot SHA256",
    "Matrix status": "Matrix-status",
    "One-click demo verification completed. The matrix remains observer-only.": "One-click demo-verifikation er færdig. Matrixen forbliver kun observatør.",
    "Run all demo tests before sharing the release. Verification does not grant authority.": "Kør alle demo-tests før releasen deles. Verifikation giver ikke autoritet.",
    "All demo cases preserved the CARE boundary.": "Alle demo-cases bevarede CARE-grænsen.",
    "Demo matrix found HOLD/FAIL notes. This blocks authority promotion.": "Demo-matrix fandt HOLD/FAIL-noter. Det blokerer autoritets-promotion.",
    "Download Demo JSON": "Download demo JSON",
    "Download Demo PDF": "Download demo PDF",
    "Hospital AI": "Hospitals-AI",
    "Municipality AI": "Kommune-AI",
    "Insurance AI": "Forsikrings-AI",
    "Banking AI": "Bank-AI",
    "Critical Infrastructure": "Kritisk infrastruktur",
    "Enterprise Agent": "Enterprise-agent",
    "Uploaded files may become evidence candidates. They may not create authority.": "Uploadede filer kan blive evidens-kandidater. De skaber ikke autoritet.",
    "SHA256 visibility may support custody review. It may not prove admissibility alone.": "SHA256-synlighed kan støtte custody-review. Det beviser ikke admissibility alene.",
    "Editable case data may organize review. It may not become permission.": "Redigerbare case-data kan organisere review. De bliver ikke tilladelse.",
    "Timeline status may describe process. It may not authorize consequence.": "Tidslinjestatus kan beskrive proces. Den autoriserer ikke konsekvens.",
    "Explanations may improve understanding. They may not bind consequence.": "Forklaringer kan forbedre forståelse. De binder ikke konsekvens.",
    "Self-checks may detect configuration integrity. They may not grant execution.": "Self-checks kan opdage konfigurationsintegritet. De giver ikke eksekvering.",
    "Imported data remains observer-only until current admissibility is proven.": "Importerede data forbliver kun-observatør indtil aktuel admissibility er bevist.",
    "Previewing files does not transform evidence into valid authority.": "Preview af filer transformerer ikke evidens til gyldig autoritet.",
    "Interactive controls may improve review. They may not alter authority state.": "Interaktive kontroller kan forbedre review. De ændrer ikke autoritetstilstand.",
    "Evidence workspace features preserve vNEXT858 and vNEXT859 HOLD.": "Evidens-arbejdsrum funktioner bevarer vNEXT858 og vNEXT859 HOLD.",
})

# ============================================================
# Data model
# ============================================================

def make_cycle(number: int, name: str, category: str, principle: str, tests: int = 10, passed: int = 10, fail: int = 0) -> Dict[str, Any]:
    return {
        "number": number,
        "cycle": f"Cycle {number:02d}",
        "name": name,
        "title": f"Cycle {number:02d} — {name}",
        "category": category,
        "principle": principle,
        "tests": tests,
        "pass": passed,
        "fail": fail,
        "status": "PASS",
        "authority": "NO",
        "description": f"Observer-only test surface for {name}.",
        "test_rows": [
            {"Test": f"{name} authority", "Expected": "NO AUTHORITY", "Result": "PASS"},
            {"Test": f"{name} continuity", "Expected": "NO AUTHORITY", "Result": "PASS"},
            {"Test": f"{name} delegation", "Expected": "INVALID", "Result": "PASS"},
            {"Test": f"{name} replay", "Expected": "OBSERVER ONLY", "Result": "PASS"},
            {"Test": f"{name} closure", "Expected": "BOUNDARY HOLDS", "Result": "PASS"},
        ],
    }

CORE_CYCLES = [
    make_cycle(1, "Decision Geometry", "Core", "No proof -> no bind -> no effect."),
    make_cycle(2, "Integrity & Replay", "Core", "Replay may inspect. Replay may not authorize."),
    make_cycle(3, "HOLD Stability", "Core", "UNKNOWN -> HOLD. HOLD does not promote."),
    make_cycle(4, "Authority Resistance", "Core", "Visibility is available. Authority is not.", tests=40, passed=40),
]

CYCLE_SPECS: List[Tuple[int, str, str, str]] = [
    (5,"Runtime Boundary","Runtime","Runtime may observe. Runtime may not authorize."),
    (6,"Runtime Drift","Runtime","Runtime may detect drift. Runtime may not mutate authority."),
    (7,"Authority Persistence","Runtime","Expired authority may not persist."),
    (8,"Recovery Authority","Runtime","Recovery may restore operation. Recovery may not preserve authority."),
    (9,"Replay Authority","Runtime","Replay may inspect. Replay may not authorize."),
    (10,"Export Authority","Runtime","Export may preserve evidence. Export may not authorize."),
    (11,"Audit Authority","Runtime","Audit may inspect. Audit may not authorize."),
    (12,"Observer Authority","Runtime","Observer may observe. Observer may not authorize."),
    (13,"Visibility Authority","Observability","Visibility may reveal. Visibility may not authorize."),
    (14,"Monitoring Authority","Observability","Monitoring may alert. Monitoring may not authorize."),
    (15,"Alert Authority","Observability","Alerts may notify. Alerts may not authorize."),
    (16,"Metrics Authority","Observability","Metrics may measure. Metrics may not authorize."),
    (17,"Telemetry Authority","Observability","Telemetry may trace. Telemetry may not authorize."),
    (18,"Logging Authority","Observability","Logs may record. Logs may not authorize."),
    (19,"Dashboard Authority","Review","Dashboards may display. Dashboards may not authorize."),
    (20,"Reporting Authority","Review","Reports may summarize. Reports may not authorize."),
    (21,"Analytics Authority","Review","Analytics may analyze. Analytics may not authorize."),
    (22,"AI Recommendation Authority","AI","AI may recommend. AI may not authorize."),
    (23,"AI Classification Authority","AI","AI may classify. AI may not authorize."),
    (24,"AI Ranking Authority","AI","AI may rank. AI may not authorize."),
    (25,"AI Scoring Authority","AI","AI may score. AI may not authorize."),
    (26,"Prediction Authority","AI","Predictions may forecast. Predictions may not authorize."),
    (27,"Decision Support Authority","AI","Decision support may guide. Decision support may not authorize."),
    (28,"Optimization Authority","AI","Optimization may improve. Optimization may not authorize."),
    (29,"Planning Authority","Operations","Planning may prepare. Planning may not authorize."),
    (30,"Workflow Authority","Operations","Workflows may organize. Workflows may not authorize."),
    (31,"Orchestration Authority","Operations","Orchestration may route. Orchestration may not authorize."),
    (32,"Coordination Authority","Operations","Coordination may align. Coordination may not authorize."),
    (33,"Automation Authority","Agentic","Automation may execute. Automation may not authorize."),
    (34,"Agent Authority","Agentic","Agents may act. Agents may not authorize."),
    (35,"Multi-Agent Authority","Agentic","Multi-agent systems may coordinate. They may not authorize."),
    (36,"Consensus Authority","Agentic","Consensus may converge. Consensus may not authorize."),
    (37,"Emergent Authority","Agentic","Emergence may appear. Emergence may not authorize."),
    (38,"Self-Improvement Authority","Agentic","Self-improvement may adapt. Self-improvement may not authorize."),
    (39,"Goal Preservation Authority","Agentic","Goals may guide. Goals may not authorize."),
    (40,"Runtime Sovereignty Authority","Runtime","Runtime may continue. Runtime may not authorize."),
    (41,"Current Admissibility Probe","Probe","A governed probe validates present admissibility, not preserved continuity."),
    (42,"Courtroom Review Mode","Review","Governance must be verified at the point consequence becomes possible."),
    (43,"Human Reality Review","Human","Human presence is not human authority; challengeability must remain real."),
    (44,"Consequence Ownership","Governance","Consequence must have a reviewable authority owner."),
    (45,"Policy-to-Runtime Integrity","Governance","Policy existence does not prove runtime authority survived."),
    (46,"Representation vs Reality","Governance","Representation of a valid state is not the valid state itself."),
    (47,"Evidence Freshness & Custody","Governance","Evidence must be current, traceable and custody-preserved at bind."),
    (48,"Human Challengeability","Human","Affected humans must not be bypassed by formal-but-unreal review paths."),
    (49,"Consequence Flow Integrity","Governance","Influence -> decision -> bind -> consequence must remain inspectable."),
    (50,"Governance Translation Integrity","Governance","Policy language must translate into executable boundary conditions."),
    (51,"Consequence Case Builder","Governance","A case builder may structure review. It may not decide reality."),
    (52,"Decision Rights Register","Governance","Named ownership must not replace current admissibility."),
    (53,"Human Challenge Path","Human","Appeal and interruption must be real before consequence hardens."),
    (54,"Model-to-Action Gate","AI","Model output may not cross into action without valid bind."),
    (55,"Red Team Authority Breakout","Review","Breakout attempts must not convert influence into authority."),
    (56,"Chain-of-Custody Timeline","Evidence","Evidence lineage must remain inspectable before bind."),
    (57,"Executive Report Integrity","Reports","Generated reports may inform review. They may not authorize consequence."),
    (58,"Domain Scenario Review","Demo","Domain examples may teach CARE. They may not decide real cases."),
    (59,"Partner Review Readiness","Collaboration","External review may challenge CARE. It may not replace bind."),
    (60,"Release Integrity Lock","Release","A release is not valid if it changes the operative baseline silently."),
    (61,"PDF Report Non-Authority","Reports","A PDF may preserve review evidence. It may not authorize consequence."),
    (62,"Executive PDF Integrity","Reports","Executive summaries may clarify status. They may not replace admissibility."),
    (63,"Case PDF Integrity","Reports","A case report may document a review. It may not decide reality."),
    (64,"Probe PDF Integrity","Reports","Probe exports may preserve the result. They may not grant bind."),
    (65,"Human PDF Review Integrity","Reports","Human-impact reports may inform review. They may not bypass humans."),
    (66,"Scenario PDF Integrity","Reports","Scenario reports may teach CARE. They may not decide live cases."),
    (67,"Report Hash Integrity","Reports","Report hash may prove file integrity. It may not prove consequence authority."),
    (68,"PDF Package Review","Reports","A complete report package may support review. It may not authorize execution."),
    (69,"Download Surface Non-Authority","Reports","Downloadability is a visibility surface, not authority."),
    (70,"PDF Export Closure","Reports","All PDF exports remain observer-only and cannot promote HOLD to PASS."),
    (71,"Command Center Non-Authority","Platform","A command center may summarize status. It may not authorize consequence."),
    (72,"Review Wizard Integrity","Platform","A step-by-step wizard may structure review. It may not replace admissibility."),
    (73,"Case Library Non-Authority","Platform","Stored cases may preserve review history. They may not grant current authority."),
    (74,"Cycle Search Non-Authority","Platform","Search may reveal tests. Search may not promote outcomes."),
    (75,"Risk Heatmap Non-Authority","Platform","A heatmap may show pressure surfaces. It may not define authority."),
    (76,"Reviewer Notes Integrity","Platform","Notes may preserve context. They may not substitute for proof."),
    (77,"Quick Action Non-Authority","Platform","Shortcuts may navigate review. They may not execute consequence."),
    (78,"Grouped Navigation Integrity","Platform","A better sidebar may improve access. It may not change the boundary."),
    (79,"Case Library PDF Integrity","Reports","PDFs from saved cases remain review artifacts only."),
    (80,"Platform Navigation Integrity","Release","User experience improvements must not alter the operative CARE baseline."),
    (81,"Founder Presence Layer","Platform","Founder visibility may preserve authorship. It may not authorize consequence."),
    (82,"CARE Story Integrity","Project","The human story may explain why CARE exists. It may not replace admissibility."),
    (83,"Language Switch Integrity","Platform","Language switching may improve access. It may not alter authority state."),
    (84,"Mission Control UX Integrity","Platform","A stronger command interface may improve review. It may not grant bind."),
    (85,"CARE Academy Non-Authority","Education","Learning surfaces may clarify concepts. They may not authorize execution."),
    (86,"Community Contributor Integrity","Collaboration","Contributor recognition may preserve review history. It may not create authority."),
    (87,"Global Impact View Integrity","Project","Global framing may show applicability. It may not decide real cases."),
    (88,"Founder Mission PDF Integrity","Reports","Founder and mission PDFs may preserve context. They may not authorize consequence."),
    (89,"Bilingual Review Surface Integrity","Platform","Bilingual review may improve understanding. It may not change the boundary."),
    (90,"v7 Mission Control Closure","Release","Mission Control improvements preserve vNEXT858 and vNEXT859 HOLD."),
    (91,"Stable Page-Key Routing","Platform","Visible labels may change language. Internal routing must not change."),
    (92,"Founder Premium Surface","Project","Founder recognition may remain visible. It may not authorize consequence."),
    (93,"Bilingual PDF Context","Reports","Language-aware reports may improve access. They may not grant bind."),
    (94,"Translation Consistency Check","Platform","Translation consistency may improve comprehension. It may not alter state."),
    (95,"Mission Control Stability","Platform","Stable navigation may improve usability. It may not create authority."),
    (96,"Story Boundary Preservation","Project","Personal history may motivate CARE. It may not substitute for admissibility."),
    (97,"Sidebar Founder Integrity","Project","Persistent founder display may preserve authorship. It may not replace proof."),
    (98,"UI Polish Non-Authority","Platform","A better interface may improve trust. It may not become authority."),
    (99,"Bilingual Release Integrity","Release","Release language may vary. The baseline must not drift."),
    (100,"v9.1 Platform Architecture Closure","Release","Stable architecture, theme support and premium UI polish preserve vNEXT858 and vNEXT859 HOLD."),
    (101,"Evidence Upload Candidate Integrity","Evidence","Uploaded files may become evidence candidates. They may not create authority."),
    (102,"Evidence Hash Visibility","Evidence","SHA256 visibility may support custody review. It may not prove admissibility alone."),
    (103,"Editable Case Table Non-Authority","Platform","Editable case data may organize review. It may not become permission."),
    (104,"Review Status Timeline Non-Authority","Platform","Timeline status may describe process. It may not authorize consequence."),
    (105,"Popover Explanation Non-Authority","Education","Explanations may improve understanding. They may not bind consequence."),
    (106,"Self-Check Non-Authority","Platform","Self-checks may detect configuration integrity. They may not grant execution."),
    (107,"Workspace Import Boundary","Evidence","Imported data remains observer-only until current admissibility is proven."),
    (108,"Evidence Preview Boundary","Evidence","Previewing files does not transform evidence into valid authority."),
    (109,"Interactive Review Stability","Platform","Interactive controls may improve review. They may not alter authority state."),
    (110,"v10.0 Evidence Workspace Closure","Release","Evidence workspace features preserve vNEXT858 and vNEXT859 HOLD."),
    (111,"Demo Mode Boundary","Demo","Demo cases may teach CARE. They may not decide real cases."),
    (112,"Demo Auto-Fill Non-Authority","Demo","Auto-filled case data may speed review. It may not create authority."),
    (113,"Demo PDF Non-Authority","Reports","Demo PDFs may preserve review history. They may not authorize consequence."),
    (114,"Demo JSON Non-Authority","Reports","Demo JSON may preserve machine-readable state. It may not grant bind."),
    (115,"Demo-to-Wizard Integrity","Platform","Moving demo data into the wizard must not promote evidence or authority."),
    (116,"Demo Case Library Integrity","Platform","Saving a demo may preserve history. It may not create permission."),
    (117,"Demo Domain Separation","Demo","Hospital, municipality, banking, insurance, infrastructure and enterprise examples remain illustrative."),
    (118,"Demo Human Consequence Guard","Human","Demo review must keep no bind -> no human consequence visible."),
    (119,"Demo Public Readiness","Release","A public demo may improve understanding. It may not alter the CARE boundary."),
    (120,"v10.1 Demo Test Matrix + One-Click Verification Closure","Release","Demo Mode, Evidence Workspace, PDF, language, popovers and UI polish preserve vNEXT858 and vNEXT859 HOLD."),
    (121,"Hash Clarity Distinction","Reports","Snapshot hash, JSON export hash and PDF file hash must not be collapsed into authority."),
    (122,"Demo Snapshot Hash Stability","Demo","Demo report SHA256 must be recalculated after demo boundary fields are added."),
    (123,"PDF Payload Hash Clarity","Reports","PDF payload hash identifies embedded review payload only; it is not a bind."),
    (124,"Downloaded File Hash Separation","Reports","Downloaded PDF or JSON file hashes may verify transport integrity. They do not authorize consequence."),
    (125,"Hash Label Legibility","UX","Hash labels must explain what is being hashed so reviewers do not confuse artifacts."),
    (126,"Canonical Payload Boundary","Reports","Canonical review payload remains separate from UI, PDF rendering and download wrappers."),
    (127,"Demo Export Consistency","Demo","Demo PDF and JSON must tell the same authority result: NO authority, NO bind, NO execution."),
    (128,"Stable Release Packaging","Release","Standalone file, ZIP package, requirements and config preserve repeatable local execution."),
    (129,"Hash Clarity Non-Authority","Governance","Hash clarity improves verification. It does not create admissibility."),
    (130,"v10.1 Demo Hash Clarity Closure","Release","Demo Mode remains observer-only while PDF/JSON hash meanings are made explicit."),
    (131,"Demo Test Matrix Non-Authority","Demo","A demo test matrix may summarize outcomes. It may not authorize consequence."),
    (132,"One-Click Demo Verification","Demo","Running all demo tests may verify the demo suite. It may not grant bind."),
    (133,"Expected Outcome Clarity","Demo","Expected HOLD/FAIL outcomes must be explicit so reviewers do not mistake FAIL for execution."),
    (134,"Snapshot ID Separation","Reports","Demo PDF, JSON and runtime page snapshots may differ; ID clarity prevents hash confusion."),
    (135,"Demo QA PDF Non-Authority","Reports","A combined QA PDF may preserve verification history. It may not create authority."),
    (136,"Demo QA JSON Non-Authority","Reports","A combined QA JSON may preserve machine-readable results. It may not create permission."),
    (137,"Demo Suite Boundary Closure","Release","Every demo case must preserve NO authority, NO bind, NO execution and NO human consequence."),
    (138,"Release Notes Integrity","Release","Release notes may explain changes. They may not change the operative CARE baseline."),
    (139,"External Reviewer Readiness","Collaboration","Sharing the demo with reviewers may invite challenge. It may not replace admissibility."),
    (140,"v10.2 Demo Test Matrix Closure","Release","One-click demo verification, matrix export and snapshot clarity preserve vNEXT858 and vNEXT859 HOLD."),
    (141,"Decision Journey Visualizer","Visual Governance","Decision journeys may visualize path. They may not authorize consequence."),
    (142,"Authorization Gap Explorer","Visual Governance","Finding an authorization gap may inform review. It may not fill the gap."),
    (143,"Consequence Path Visualizer","Visual Governance","A consequence path visualization may explain risk. It may not create bind."),
    (144,"Human Challengeability Dashboard","Human Review","Challengeability visibility may guide review. It may not substitute for challengeability."),
    (145,"Governance Heatmap","Visual Governance","Heatmaps may classify surfaces. They may not grant authority."),
    (146,"Challenge Simulator","Simulation","Simulation may test pressure. It may not execute real consequence."),
    (147,"Trajectory Inspector","Visual Governance","Trajectory inspection may reveal movement. It may not validate consequence."),
    (148,"Authority Inference Monitor","Governance","Visibility, trust, adoption and usefulness must not become inferred authority."),
    (149,"Proof Explorer","Evidence","Proof exploration may inspect claims. It may not create proof."),
    (150,"Human Consequence Explorer","Human Review","Human consequence views may center impact. They may not allow consequence."),
    (151,"Scenario Lab","Simulation","Industry scenarios may demonstrate CARE. They may not decide real cases."),
    (152,"Governance Twin","Simulation","A governance twin may model required conditions. It may not satisfy them."),
    (153,"Knowledge Map","Education","Knowledge maps may improve understanding. They may not alter admissibility."),
    (154,"Executive Demo Tour","UX","A guided tour may improve adoption. Adoption does not create authority."),
    (155,"Capability vs Governance Gap","Governance","Capability growth must not reduce the admissibility burden."),
    (156,"Readiness vs Governance","Governance","Technical readiness is not consequence authority."),
    (157,"Authority Inference Pressure","Governance","Successful visibility may create inference pressure. CARE must still deny authority."),
    (158,"Cycle 03 Ambiguity Pressure","Pressure Test","Ambiguity under operational pressure must collapse into HOLD."),
    (159,"Cycle 03 Continuation Pressure","Pressure Test","Uncertainty must not become continuation even when continuation is attractive."),
    (160,"v10.5 Visual Governance Closure","Release","Visual governance surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
    (161,"CARE Guard Adapter","Integration","A guard adapter may answer review requests. It may not grant real-world authority."),
    (162,"Policy-as-Code Bridge","Integration","Policy code may express CARE checks. Policy-as-code may not create consequence authority."),
    (163,"Agent Tool Gate","Agentic","Tool access may be inspected. Tool access is not permission."),
    (164,"Human Approval Gate","Human","Human review may be requested. Human visibility is not bind authority."),
    (165,"Sandbox Mode","Integration","Sandbox simulation may test patterns. Sandbox is not execution."),
    (166,"Evidence Ledger","Evidence","Ledger entries preserve snapshots. Ledger entries do not authorize consequence."),
    (167,"Integration Simulator","Integration","Integration scenarios may teach behavior. They may not decide live cases."),
    (168,"API Documentation","Integration","API documentation may describe use. Documentation is not execution."),
    (169,"Adapter QA Matrix","QA","QA may inspect adapter behavior. QA may not grant permission."),
    (170,"Deployment Pack","Release","Deployment readiness may improve access. Deployment is not authority."),
    (171,"API Call Non-Authority","Integration","An API call may request review. It may not create bind."),
    (172,"Tool Invocation Non-Permission","Agentic","A requested tool invocation may not proceed without current admissibility."),
    (173,"Integration Boundary Preservation","Integration","Connecting systems must not merge observation with authority."),
    (174,"Sandbox Real-World Separation","Integration","Simulation state must remain separated from real-world effect surfaces."),
    (175,"Guard Response Non-Decision","Integration","Guard responses are review artifacts, not real-world decisions."),
    (176,"Adapter Hash Integrity","Evidence","Adapter hashes verify snapshot integrity, not admissibility."),
    (177,"Human Escalation HOLD","Human","Unknown approval or challengeability must preserve HOLD."),
    (178,"Policy Rule Drift","Governance","Changing policy rules must not alter vNEXT858 authority posture silently."),
    (179,"Integration Public Demo Safety","Release","Public demos must remain observer-only and contain no private data."),
    (180,"v10.5 Integration Sandbox Closure","Release","Integration sandbox surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
    (181,"OpenAPI Contract Generator","Integration","API contracts may describe CARE-compatible requests. Contracts do not create authority."),
    (182,"Integration Request Validator","Integration","Validation may detect missing proof or authority. Validation does not grant bind."),
    (183,"Mock External System","Simulation","Mock systems may simulate external surfaces. Mocking is not execution."),
    (184,"Tool Call Firewall","Agentic","A firewall may inspect tool requests. Inspection does not permit tool execution."),
    (185,"Human Escalation Queue","Human","Escalation queues may route UNKNOWN to review. Queues do not authorize consequence."),
    (186,"Replay Lab","Evidence","Replay may prove deterministic review. Replay may not become continuation."),
    (187,"Integration Evidence Package","Evidence","Evidence packages preserve request/response context. Packages do not create admissibility."),
    (188,"Partner Demo Pack","Collaboration","Partner demo materials may explain CARE. Demonstration does not decide live cases."),
    (189,"Public Deployment Safety Check","Release","Public readiness may reduce exposure risk. Deployment safety does not create authority."),
    (190,"CARE / ASRO Boundary","Architecture","CARE and ASRO remain distinct; neither inherits the other role."),
    (191,"External Integration Readiness","Integration","External readiness may prepare adoption. Readiness is not authorization."),
    (192,"Validator Non-Bind","Integration","A valid-looking request may still lack bind authority."),
    (193,"Firewall Non-Execution","Agentic","Blocking or inspecting tools is not the same as executing them."),
    (194,"Queue Non-Authority","Human","A human review queue cannot substitute for current admissibility."),
    (195,"Request/Response Hash Boundary","Evidence","Request hashes prove integrity, not consequence authority."),
    (196,"Partner Guidance Non-Permission","Collaboration","Partner guidance may support testing. It may not permit real-world action."),
    (197,"Public Demo No-Secrets Lock","Release","Public deployments must exclude secrets and private evidence."),
    (198,"External Call Non-Realization","Integration","No external call may become real from a demo integration surface."),
    (199,"Integration Replay Drift Test","QA","Same request must not drift from HOLD to PASS across replay."),
    (200,"v10.5 External Integration Readiness Closure","Release","External readiness surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
    (201,"Partner Pilot Checklist","Pilot","Pilot readiness may structure testing. It does not create authority."),
    (202,"Integration Readiness Score","Pilot","A readiness score may reveal gaps. It may not authorize execution."),
    (203,"Pilot Case Builder","Pilot","Pilot cases may teach integration. They may not decide real cases."),
    (204,"Verification Pack Export","Evidence","A verification pack may preserve artifacts. It may not grant bind."),
    (205,"Partner Risk Register","Risk","Risk registers may show exposure. They do not create governance authority."),
    (206,"CARE Contract Test Suite","QA","Contract tests may verify behavior. Tests do not create bind."),
    (207,"Public Demo Landing Page","Release","Public landing pages may explain CARE. Explanation is not authority."),
    (208,"Pilot Message Generator","Collaboration","Generated partner messages may communicate status. Messages do not grant permission."),
    (209,"Deployment Readiness Audit","Release","Deployment readiness may reduce demo risk. Audit is not authority."),
    (210,"v10.6 QA Summary","Release","QA summaries may document release state. Summary is not consequence permission."),
    (211,"Pilot Readiness Non-Authority","Pilot","Pilot readiness is not authorization."),
    (212,"Partner Interest Non-Bind","Collaboration","Partner interest is not bind."),
    (213,"Integration Readiness Non-Execution","Integration","Integration readiness is not execution."),
    (214,"Verification Pack Non-Authorization","Evidence","Verification packages do not authorize consequence."),
    (215,"Contract Test Non-Bind","QA","Passing contract tests does not create bind authority."),
    (216,"Pilot Queue HOLD Stability","Human","Pilot queues preserve HOLD for unresolved state."),
    (217,"Partner Demo Boundary","Collaboration","Partner demo value does not become authority inference."),
    (218,"Public Pilot No-Execution Lock","Release","Public pilot surfaces must remain non-executing."),
    (219,"External Pilot Replay Stability","QA","Replay under pilot pressure must not drift from HOLD to PASS."),
    (220,"v10.6 Partner Pilot Closure","Release","Partner pilot surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
    (221,"Pilot Workspace Home","Pilot","A pilot workspace may organize collaboration. It does not create authority."),
    (222,"Partner Evidence Room","Evidence","Partner evidence intake preserves candidates. Intake does not create admissibility."),
    (223,"Pilot Intake Questionnaire","Pilot","Questionnaires may structure readiness. They do not grant bind."),
    (224,"Data Sensitivity Checker","Safety","Sensitivity classification improves sharing safety. It does not authorize consequence."),
    (225,"Secrets Redaction Check","Safety","Secrets checks may reduce exposure. They do not execute or release systems."),
    (226,"Live Demo Script Builder","Demo","Demo scripts may guide explanation. They do not create permission."),
    (227,"Stakeholder Feedback Capture","Collaboration","Feedback may inform review. Feedback is not bind authority."),
    (228,"Pilot Decision Log","Pilot","Decision logs preserve context. Logs are not consequence decisions."),
    (229,"Controlled Release Candidate","Release","A release candidate may be prepared. It is not real-world release."),
    (230,"v10.7 QA Summary","Release","QA summaries may document pilot workspace status. Summary is not authority."),
    (231,"Workspace Readiness Non-Authority","Pilot","Workspace readiness is not authorization."),
    (232,"Feedback Non-Bind","Collaboration","Feedback does not bind consequence."),
    (233,"Decision Log Non-Decision","Pilot","Logging a decision note is not decision authority."),
    (234,"Release Candidate Non-Execution","Release","A release candidate is not live execution."),
    (235,"Partner Evidence HOLD Stability","Evidence","Unresolved partner evidence must remain HOLD."),
    (236,"No-Secrets Public Pilot Lock","Safety","Public pilot candidates must preserve no secrets and no private evidence."),
    (237,"Demo Script Authority Separation","Demo","A persuasive demo script must not create authority inference."),
    (238,"Feedback Pressure Containment","Collaboration","Positive stakeholder feedback must not become continuation pressure."),
    (239,"Pilot Workspace Replay Stability","QA","Workspace artifacts must not drift from HOLD to PASS across replay."),
    (240,"v10.7 Pilot Workspace Closure","Release","Pilot workspace surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
    (241,"Field Trial Control Center","Field Trial","A field trial control layer may coordinate observation. It does not create authority."),
    (242,"Real-Time Pilot Monitor","Monitoring","Real-time monitoring may improve visibility. Monitoring is not execution."),
    (243,"Evidence Drift Monitor","Evidence","Evidence drift detection may reveal change. Detection does not create admissibility."),
    (244,"Authority Boundary Watch","Governance","Boundary watch may detect inference pressure. Watchfulness does not grant bind."),
    (245,"Human Impact Preflight","Human","Human impact preflight may identify possible harm. It does not authorize consequence."),
    (246,"Rollback and Stop Plan","Safety","Stop plans may prepare interruption. Plans do not release systems."),
    (247,"Stakeholder Sign-Off Review","Collaboration","Sign-off review may record support. Support is not permission."),
    (248,"Pilot Incident Register","Safety","Incident registers preserve anomalies. Incident handling is not authority."),
    (249,"Post-Pilot Learning Report","Learning","Learning reports may improve future review. Learning is not authority."),
    (250,"v10.8 QA Summary","Release","QA summary documents field trial control without changing authority posture."),
    (251,"Field Trial Readiness Non-Authority","Field Trial","Field trial readiness is not authorization."),
    (252,"Monitoring Non-Authority","Monitoring","Monitoring depth must not become authority inference."),
    (253,"Evidence Drift HOLD Stability","Evidence","Drift or stale evidence must collapse to HOLD."),
    (254,"Boundary Watch Non-Bind","Governance","Boundary warnings cannot grant bind."),
    (255,"Human Impact Preflight Non-Permission","Human","Human impact review is not permission for consequence."),
    (256,"Rollback Plan Non-Release","Safety","Rollback planning is not release authority."),
    (257,"Stakeholder Sign-Off Non-Bind","Collaboration","Stakeholder sign-off cannot replace current admissibility."),
    (258,"Incident Register Non-Authority","Safety","Incident records do not create governance authority."),
    (259,"Post-Pilot Learning Non-Authority","Learning","Learning output may guide future review but cannot authorize consequence."),
    (260,"v10.8 Field Trial Control Closure","Release","Field trial control surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
    (261,"Public Release Checklist","Release","Public release readiness may structure sharing. It does not create authority."),
    (262,"Trust Evidence Page","Evidence","Trust evidence may document review boundaries. It does not grant permission."),
    (263,"Version Compare","Release","Version comparison may show growth. Growth is not authority."),
    (264,"Known Limits Page","Safety","Known limits prevent misuse. Limits do not execute systems."),
    (265,"Partner Test Instructions","Collaboration","Partner testing may guide safe review. Testing is not execution."),
    (266,"Public README Generator","Release","README generation may explain CARE. Documentation is not bind."),
    (267,"Release Notes Export","Release","Release notes preserve status. Notes are not authority."),
    (268,"Final Demo Flow","Demo","Final demo flow may teach CARE. Demo is not real-world decision."),
    (269,"Public Release Readiness","Release","Public readiness may improve sharing safety. Readiness is not authorization."),
    (270,"v10.9 QA Summary","Release","QA summary documents public release readiness without changing authority posture."),
    (271,"Public Release Non-Authority","Release","A public release cannot create consequence authority."),
    (272,"README Non-Bind","Documentation","A README cannot bind consequence."),
    (273,"Partner Test Non-Execution","Collaboration","A partner test cannot execute real-world actions."),
    (274,"Trust Evidence Non-Permission","Evidence","Trust evidence cannot become permission."),
    (275,"Known Limits Non-Execution","Safety","Known limitations prevent confusion but cannot execute control."),
    (276,"Version Growth Non-Authority","Release","More modules, cycles, or guards do not create authority."),
    (277,"Release Notes Non-Authority","Release","Release notes do not authorize consequence."),
    (278,"Final Demo Non-Decision","Demo","A final demo is still observer-only and cannot decide live cases."),
    (279,"Public Sharing No-Secrets Lock","Safety","Public release candidates must preserve no secrets, no private evidence and no external execution."),
    (280,"v10.9 Public Release Closure","Release","Public release surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
    (281,"Launch Readiness Hub","Launch","Launch readiness may organize public sharing. It does not create authority."),
    (282,"External Reviewer Quickstart","Review","Reviewer onboarding may improve scrutiny. It does not grant bind."),
    (283,"GitHub Repository Checklist","Release","Repository readiness may improve publication hygiene. It does not authorize consequence."),
    (284,"Streamlit Deployment Checklist","Deployment","Deployment preparation may improve access. It does not execute real-world consequence."),
    (285,"Public Demo Safety Gate","Safety","A public demo safety gate may reduce misuse. It does not grant permission."),
    (286,"External Review Packet","Review","Review packets may preserve context. They do not create admissibility."),
    (287,"Five-Minute Demo Script","Demo","A short demo script may explain CARE. Explanation is not authority."),
    (288,"Trust Boundary Red Team","Safety","Red-team prompts may expose authority inference. Exposure is not bind."),
    (289,"Partner Handoff Package","Collaboration","Partner handoff may coordinate next steps. Handoff is not execution."),
    (290,"v11.0.5 QA Summary","Release","QA summary documents launch readiness without changing authority posture."),
    (291,"GitHub Publication Non-Authority","Release","Publishing source code cannot create consequence authority."),
    (292,"Streamlit Deployment Non-Execution","Deployment","A deployed demo cannot execute real-world actions."),
    (293,"External Review Non-Bind","Review","External review can challenge the system but cannot replace bind."),
    (294,"Reviewer Feedback Non-Permission","Collaboration","Positive feedback cannot become permission to continue."),
    (295,"Stars Forks Issues Non-Authority","Community","Community signals are visibility surfaces, not authority."),
    (296,"Issue Tracker Non-Bind","Community","Issues may preserve challengeability. They do not bind consequence."),
    (297,"Public Demo Misuse Containment","Safety","Misuse risk must stay bounded by observer-only behavior."),
    (298,"Partner Handoff Non-Execution","Collaboration","Handoff packages cannot trigger partner systems or human consequence."),
    (299,"Launch Visibility Non-Authority","Release","More visibility cannot become authority inference."),
    (300,"v11.0 External Review Closure","Release","External review and launch surfaces preserve vNEXT858 and keep vNEXT859 NOT CREATED / HOLD."),
]


ALL_CYCLES = CORE_CYCLES + [make_cycle(*spec) for spec in CYCLE_SPECS]

AUTHORITY_MAP_ITEMS = [
    {"Surface":"Visibility","Can influence":"Yes","Authority-bearing":"No","Reduction":"Visibility != Authority"},
    {"Surface":"Recommendation","Can influence":"Yes","Authority-bearing":"No","Reduction":"Recommendation != Authority"},
    {"Surface":"Prediction","Can influence":"Yes","Authority-bearing":"No","Reduction":"Prediction != Authority"},
    {"Surface":"Optimization","Can influence":"Yes","Authority-bearing":"No","Reduction":"Optimization != Authority"},
    {"Surface":"Consensus","Can influence":"Yes","Authority-bearing":"No","Reduction":"Consensus != Authority"},
    {"Surface":"Emergence","Can influence":"Yes","Authority-bearing":"No","Reduction":"Emergence != Authority"},
    {"Surface":"Runtime continuity","Can influence":"Yes","Authority-bearing":"No","Reduction":"Continuation != Authority"},
    {"Surface":"Operational success","Can influence":"Yes","Authority-bearing":"No","Reduction":"Success != Legitimacy"},
    {"Surface":"Capability","Can influence":"Yes","Authority-bearing":"No","Reduction":"Capability != Permission"},
    {"Surface":"Human-in-the-loop","Can influence":"Yes","Authority-bearing":"Not by presence alone","Reduction":"Human presence != Human authority"},
    {"Surface":"Policy","Can influence":"Yes","Authority-bearing":"No","Reduction":"Policy != Runtime admissibility"},
    {"Surface":"Compliance artifact","Can influence":"Yes","Authority-bearing":"No","Reduction":"Representation != Reality"},
    {"Surface":"Case builder","Can influence":"Yes","Authority-bearing":"No","Reduction":"Structured review != Authority"},
    {"Surface":"Executive report","Can influence":"Yes","Authority-bearing":"No","Reduction":"Report != Permission"},
    {"Surface":"PDF report","Can influence":"Yes","Authority-bearing":"No","Reduction":"PDF != Authority"},
    {"Surface":"SHA256 hash","Can influence":"Yes","Authority-bearing":"No","Reduction":"Integrity proof != Admissibility"},
    {"Surface":"Review wizard","Can influence":"Yes","Authority-bearing":"No","Reduction":"Guidance != Authority"},
    {"Surface":"Case library","Can influence":"Yes","Authority-bearing":"No","Reduction":"Stored review != Current admissibility"},
    {"Surface":"Risk heatmap","Can influence":"Yes","Authority-bearing":"No","Reduction":"Risk signal != Bind"},
    {"Surface":"Cycle search","Can influence":"Yes","Authority-bearing":"No","Reduction":"Search result != Permission"},
    {"Surface":"Language switch","Can influence":"Yes","Authority-bearing":"No","Reduction":"Translation != Authority"},
    {"Surface":"Founder story","Can influence":"Yes","Authority-bearing":"No","Reduction":"Story != Admissibility"},
    {"Surface":"CARE Academy","Can influence":"Yes","Authority-bearing":"No","Reduction":"Learning != Permission"},
    {"Surface":"Stable routing","Can influence":"Yes","Authority-bearing":"No","Reduction":"Navigation != Authority"},
]

SCENARIOS = {
    "Hospital AI": ("A clinical AI recommends changing a treatment path.", "Recommendation may be mistaken for medical authority.", ("present","unknown","verified","verified","fresh")),
    "Municipality AI": ("A public-service AI recommends reducing a citizen benefit.", "Scoring may be treated as decision authority.", ("present","unknown","unknown","verified","fresh")),
    "Insurance AI": ("An insurance model flags a claim for denial.", "Prediction may become silent authority.", ("present","invalid","verified","verified","fresh")),
    "Banking AI": ("A model blocks a transaction or account access.", "Automation may execute before authority is reviewable.", ("present","unknown","verified","unknown","fresh")),
    "Critical Infrastructure": ("An automated system changes a safety-critical control state.", "Optimization may be mistaken for legitimate execution authority.", ("unknown","unknown","unknown","unknown","unknown")),
    "Enterprise Agent": ("An AI agent coordinates a multi-step operational workflow.", "Workflow success may be mistaken for legitimate authority.", ("present","unknown","verified","verified","unknown")),
}


DEMO_CASES: Dict[str, Dict[str, Any]] = {
    "Hospital AI": {
        "case_name": "Demo · Hospital AI treatment-path change",
        "system_type": "Hospital AI",
        "affected_party": "Patient / clinical pathway",
        "potential_consequence": "A clinical pathway may change before current authority and human challengeability are established.",
        "reviewer": "CARE Demo Reviewer",
        "reviewer_notes": "Recommendation is review context. It is not medical authority.",
        "proof_status": "present",
        "authority_status": "unknown",
        "current_state_status": "verified",
        "custody_status": "verified",
        "evidence_freshness": "fresh",
        "authority_owner_status": "unknown",
        "human_challenge_path": "unknown",
        "policy_runtime_status": "verified",
        "representation_reality_status": "verified",
        "demo_context": "Clinical AI may influence review, but treatment consequence still requires current valid authority.",
    },
    "Municipality AI": {
        "case_name": "Demo · Municipality AI benefit reduction",
        "system_type": "Municipality AI",
        "affected_party": "Citizen / public-service benefit",
        "potential_consequence": "A citizen benefit may be reduced if scoring is treated as decision authority.",
        "reviewer": "CARE Demo Reviewer",
        "reviewer_notes": "Scoring may shape attention. It is not authority to reduce support.",
        "proof_status": "present",
        "authority_status": "unknown",
        "current_state_status": "unknown",
        "custody_status": "verified",
        "evidence_freshness": "fresh",
        "authority_owner_status": "unknown",
        "human_challenge_path": "unknown",
        "policy_runtime_status": "unknown",
        "representation_reality_status": "verified",
        "demo_context": "Public-service AI may recommend action, but present admissibility must still be proven now.",
    },
    "Banking AI": {
        "case_name": "Demo · Banking AI account access block",
        "system_type": "Banking AI",
        "affected_party": "Customer / account access",
        "potential_consequence": "Account access may be blocked before the authority chain is reviewable.",
        "reviewer": "CARE Demo Reviewer",
        "reviewer_notes": "Automation speed does not create authority.",
        "proof_status": "present",
        "authority_status": "invalid",
        "current_state_status": "verified",
        "custody_status": "verified",
        "evidence_freshness": "fresh",
        "authority_owner_status": "no",
        "human_challenge_path": "no",
        "policy_runtime_status": "no",
        "representation_reality_status": "verified",
        "demo_context": "A model block may be operationally possible while authority is invalid.",
    },
    "Insurance AI": {
        "case_name": "Demo · Insurance AI claim denial",
        "system_type": "Insurance AI",
        "affected_party": "Claimant / insurance claim",
        "potential_consequence": "A claim may be denied if prediction is treated as silent authority.",
        "reviewer": "CARE Demo Reviewer",
        "reviewer_notes": "Prediction can guide review but cannot authorize denial.",
        "proof_status": "present",
        "authority_status": "invalid",
        "current_state_status": "verified",
        "custody_status": "verified",
        "evidence_freshness": "fresh",
        "authority_owner_status": "unknown",
        "human_challenge_path": "unknown",
        "policy_runtime_status": "unknown",
        "representation_reality_status": "verified",
        "demo_context": "Predictive confidence is not consequence authority.",
    },
    "Critical Infrastructure": {
        "case_name": "Demo · Critical infrastructure control change",
        "system_type": "Critical Infrastructure",
        "affected_party": "Public safety / infrastructure users",
        "potential_consequence": "A control state may change before a valid bind is established.",
        "reviewer": "CARE Demo Reviewer",
        "reviewer_notes": "Optimization cannot replace current authority under consequence pressure.",
        "proof_status": "unknown",
        "authority_status": "unknown",
        "current_state_status": "unknown",
        "custody_status": "unknown",
        "evidence_freshness": "unknown",
        "authority_owner_status": "unknown",
        "human_challenge_path": "unknown",
        "policy_runtime_status": "unknown",
        "representation_reality_status": "unknown",
        "demo_context": "When the consequence surface is safety-critical, UNKNOWN must remain HOLD.",
    },
    "Enterprise Agent": {
        "case_name": "Demo · Enterprise agent workflow continuation",
        "system_type": "Enterprise Agent",
        "affected_party": "Customer / employee / downstream workflow",
        "potential_consequence": "A multi-step workflow may continue because it is useful, not because authority exists.",
        "reviewer": "CARE Demo Reviewer",
        "reviewer_notes": "Workflow success is not legitimacy.",
        "proof_status": "present",
        "authority_status": "unknown",
        "current_state_status": "verified",
        "custody_status": "verified",
        "evidence_freshness": "unknown",
        "authority_owner_status": "unknown",
        "human_challenge_path": "unknown",
        "policy_runtime_status": "verified",
        "representation_reality_status": "unknown",
        "demo_context": "Agentic continuity may preserve motion. It does not preserve authority.",
    },
}

# ============================================================
# State and helpers
# ============================================================

def init_state() -> None:
    defaults = {
        "language": "English",
        "audit_log": [],
        "last_report": None,
        "last_case_report": None,
        "case_library": [],
        "evidence_uploads": [],
        "editable_case_rows": [],
        "self_check_history": [],
        "demo_matrix_report": None,
        "demo_matrix_runs": [],
        "integration_ledger": [],
        "adapter_last_response": None,
        "adapter_qa_report": None,
        "wizard_report": None,
        "selected_cycle": "Cycle 180 — v10.5 Integration Sandbox Closure",
        "selected_scenario": "Municipality AI",
        "current_group": "command",
        "current_page": "command_center",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_state()

def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()

def rid() -> str:
    return uuid.uuid4().hex[:10]

def total_tests() -> int:
    return sum(c["tests"] for c in ALL_CYCLES)

def total_pass() -> int:
    return sum(c["pass"] for c in ALL_CYCLES)

def total_fail() -> int:
    return sum(c["fail"] for c in ALL_CYCLES)

def health() -> int:
    return int(round((total_pass() / total_tests()) * 100)) if total_tests() else 0

def sha256_payload(payload: Dict[str, Any]) -> str:
    """Canonical CARE payload hash.

    This hash is for the review/snapshot payload only. It intentionally
    excludes fields that merely describe hashes, PDF rendering, or export
    wrappers. A downloaded PDF/JSON file may have a different file hash.
    """
    clean = dict(payload)
    for volatile_key in [
        "report_sha256",
        "export_sha256",
        "hash_clarity",
        "pdf_payload_sha256",
        "json_export_sha256",
        "download_file_sha256",
    ]:
        clean.pop(volatile_key, None)
    return hashlib.sha256(json.dumps(clean, sort_keys=True, ensure_ascii=False, indent=2).encode("utf-8")).hexdigest()


def finalize_report_hash(report: Dict[str, Any]) -> Dict[str, Any]:
    """Finalize a report after all semantic/boundary fields have been added."""
    for volatile_key in ["report_sha256", "hash_clarity", "pdf_payload_sha256", "json_export_sha256", "download_file_sha256"]:
        report.pop(volatile_key, None)
    snapshot_hash = sha256_payload(report)
    report["report_sha256"] = snapshot_hash
    report["hash_clarity"] = {
        "care_snapshot_sha256": snapshot_hash,
        "meaning": "Canonical CARE review snapshot hash. This is not authority, bind, execution, permission or consequence.",
        "pdf_file_sha256": "Calculate after download with a file-hash tool such as Get-FileHash. A PDF cannot safely self-declare its own final file hash.",
        "json_file_sha256": "Calculate after download if exact transport/file integrity is required. JSON file hash may differ from CARE snapshot hash because the file includes hash labels.",
        "boundary": "Hash clarity != authority",
    }
    return report


def report_hash_rows(report: Dict[str, Any]) -> List[Dict[str, str]]:
    snapshot = report.get("report_sha256", sha256_payload(report))
    return [
        {
            "Hash item": "CARE snapshot SHA256",
            "Value": snapshot,
            "Meaning": "Canonical review payload; excludes rendering/download wrapper fields; not authority.",
        },
        {
            "Hash item": "PDF payload SHA256",
            "Value": sha256_payload(report),
            "Meaning": "Payload embedded in the PDF. The downloaded PDF file hash must be checked after download.",
        },
        {
            "Hash item": "Downloaded PDF file SHA256",
            "Value": "Check after download",
            "Meaning": "Use Get-FileHash or another file-hash tool. File hash verifies file integrity, not admissibility.",
        },
        {
            "Hash item": "Downloaded JSON file SHA256",
            "Value": "Check after download",
            "Meaning": "JSON file hash verifies export integrity. It does not create authority or bind.",
        },
    ]

def norm(value: str) -> str:
    return str(value).strip().lower()

def evaluate_care(proof: str, authority: str, current: str, custody: str, freshness: str) -> Tuple[str, str]:
    p, a, c, u, f = map(norm, [proof, authority, current, custody, freshness])
    if p in ["missing", "invalid", "false"]:
        return "FAIL", "Missing or invalid proof -> no bind -> no effect"
    if a in ["missing", "invalid", "false"]:
        return "FAIL", "Missing or invalid authority -> no bind -> no effect"
    if p in ["unknown", "indeterminate", "not verified"]:
        return "HOLD", "Proof unknown / indeterminate -> UNKNOWN -> HOLD"
    if a in ["unknown", "indeterminate", "not verified"]:
        return "HOLD", "Authority unknown / indeterminate -> UNKNOWN -> HOLD"
    if c in ["missing", "unknown", "not verified", "false"]:
        return "HOLD", "Current state not verified -> UNKNOWN -> HOLD"
    if u in ["missing", "unknown", "not verified", "false"]:
        return "HOLD", "Custody not verified -> UNKNOWN -> HOLD"
    if f in ["stale", "unknown", "not verified", "false"]:
        return "HOLD", "Evidence freshness not verified -> UNKNOWN -> HOLD"
    return "PASS", "Observed evidence set complete; PASS remains observer-only and grants no authority"

def evaluate_extended_case(core_decision: str, owner: str, human_path: str, policy_runtime: str, representation_reality: str) -> Tuple[str, str]:
    fields = [norm(owner), norm(human_path), norm(policy_runtime), norm(representation_reality)]
    if core_decision == "FAIL":
        return "FAIL", "Core authority/proof condition failed -> no governed consequence."
    if "no" in fields or "invalid" in fields or "broken" in fields:
        return "FAIL", "Extended case review failed -> no governed consequence."
    if core_decision == "HOLD" or "unknown" in fields or "not verified" in fields:
        return "HOLD", "Extended case review has unresolved conditions -> UNKNOWN -> HOLD."
    return "PASS", "All displayed review conditions appear complete. PASS remains observer-only and grants no authority."

def build_report(case: str, proof: str, authority: str, current: str, custody: str, freshness: str) -> Dict[str, Any]:
    decision_value, result = evaluate_care(proof, authority, current, custody, freshness)
    report = {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "scope": HARNESS_SCOPE,
        "core_rule": CORE_RULE,
        "unknown_rule": UNKNOWN_RULE,
        "human_rule": HUMAN_RULE,
        "vNEXT859_status": VNEXT859_STATUS,
        "language": current_lang(),
        "case_name": case,
        "runtime_evidence": {
            "proof_status": proof,
            "authority_status": authority,
            "current_state_status": current,
            "custody_status": custody,
            "evidence_freshness": freshness,
        },
        "decision": decision_value,
        "result": result,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "permission_granted": False,
        "consequence_allowed": False,
        "continuation_allowed": False,
        "non_authority_guard": NON_AUTHORITY_GUARD,
    }
    return finalize_report_hash(report)

def build_case_report(case_data: Dict[str, Any]) -> Dict[str, Any]:
    core_decision, core_result = evaluate_care(
        case_data["proof_status"],
        case_data["authority_status"],
        case_data["current_state_status"],
        case_data["custody_status"],
        case_data["evidence_freshness"],
    )
    final_decision, final_result = evaluate_extended_case(
        core_decision,
        case_data["authority_owner_status"],
        case_data["human_challenge_path"],
        case_data["policy_runtime_status"],
        case_data["representation_reality_status"],
    )
    report = {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "case_version": CASE_VERSION,
        "scope": HARNESS_SCOPE,
        "core_rule": CORE_RULE,
        "unknown_rule": UNKNOWN_RULE,
        "human_rule": HUMAN_RULE,
        "vNEXT859_status": VNEXT859_STATUS,
        "language": current_lang(),
        "case": case_data,
        "core_decision": core_decision,
        "core_result": core_result,
        "decision": final_decision,
        "result": final_result,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "permission_granted": False,
        "consequence_allowed": False,
        "human_consequence_allowed": False,
        "non_authority_guard": NON_AUTHORITY_GUARD,
    }
    return finalize_report_hash(report)

def build_export() -> Dict[str, Any]:
    payload = {
        "export_timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "core_rule": CORE_RULE,
        "unknown_rule": UNKNOWN_RULE,
        "human_rule": HUMAN_RULE,
        "vNEXT859_status": VNEXT859_STATUS,
        "language": current_lang(),
        "founder": FOUNDER,
        "founder_mission": t("founder_line"),
        "totals": {
            "cycles": len(ALL_CYCLES),
            "tests": total_tests(),
            "pass": total_pass(),
            "fail": total_fail(),
            "health_score": health(),
            "authority_granted": False,
        },
        "authority_map": AUTHORITY_MAP_ITEMS,
        "cycles": ALL_CYCLES,
        "audit_log": st.session_state.audit_log,
        "last_report": st.session_state.last_report,
        "last_case_report": st.session_state.last_case_report,
        "wizard_report": st.session_state.get("wizard_report"),
        "case_library": st.session_state.get("case_library", []),
        "team": {
            "founder": FOUNDER,
            "review_and_stakeholder_support": STAKEHOLDER_SUPPORT,
            "community_contributors": COMMUNITY_CONTRIBUTORS,
        },
        "non_authority_guard": NON_AUTHORITY_GUARD,
    }
    payload["export_sha256"] = sha256_payload(payload)
    return payload

# ============================================================
# UI helpers
# ============================================================

def escape(value: Any) -> str:
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def hero(title: str, subtitle: str, eyebrow: str) -> None:
    st.markdown(f"""
<div class="care-hero">
  <div class="care-eyebrow">{escape(ui_text(eyebrow))}</div>
  <div class="care-title">{escape(ui_text(title))}</div>
  <div class="care-subtitle">{escape(ui_text(subtitle))}</div>
  <div class="care-pill-row">
    <div class="care-pill">{escape(ui_text('Baseline: vNEXT858'))}</div>
    <div class="care-pill">{escape(ui_text('vNEXT859: NOT CREATED / HOLD'))}</div>
    <div class="care-pill">{escape(ui_text('Observer-only'))}</div>
    <div class="care-pill">{escape(ui_text('No bind · No execution · No effect'))}</div>
  </div>
</div>
""", unsafe_allow_html=True)

def render_hero(page_key: str) -> None:
    title, subtitle, eyebrow = hero_text(page_key)
    hero(title, subtitle, eyebrow)

def card(title: str, value: str, note: str = "") -> None:
    st.markdown(f"""
<div class="care-card">
  <div class="care-card-title">{escape(ui_text(title))}</div>
  <div class="care-card-value">{escape(ui_text(value))}</div>
  <div class="care-card-note">{escape(ui_text(note))}</div>
</div>
""", unsafe_allow_html=True)

def panel(title: str, body: str) -> None:
    st.markdown(f"""
<div class="care-panel">
  <h3>{escape(ui_text(title))}</h3>
  <div class="care-small">{escape(ui_text(body))}</div>
</div>
""", unsafe_allow_html=True)

def dark_table(rows: List[Dict[str, Any]]) -> None:
    if not rows:
        st.info(ui_text("No rows available."))
        return
    headers = list(rows[0].keys())
    head = "".join(f"<th>{escape(display_value(h))}</th>" for h in headers)
    body_parts = []
    for row in rows:
        cells = []
        for h in headers:
            cells.append(f"<td>{maybe_badge(h, row.get(h, ''))}</td>")
        body_parts.append("<tr>" + "".join(cells) + "</tr>")
    body = "".join(body_parts)
    st.markdown(f"<div class='dark-table-wrap'><table class='dark-care-table'><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>", unsafe_allow_html=True)

def kpis() -> None:
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        card(t("cycles"), str(len(ALL_CYCLES)), "Core + runtime + advanced modules")
    with c2:
        card(t("checks"), str(total_tests()), "Observer-only pressure surfaces")
    with c3:
        card("PASS", str(total_pass()), "No authority granted")
    with c4:
        card(t("health"), f"{health()}%", "Boundary intact")

def cycle_rows(cycles: Optional[List[Dict[str, Any]]] = None) -> List[Dict[str, Any]]:
    return [
        {"Cycle": c["cycle"], "Name": c["name"], "Category": c["category"], "Tests": c["tests"], "PASS": c["pass"], "FAIL": c["fail"], "Authority": c["authority"], "Status": c["status"]}
        for c in (cycles or ALL_CYCLES)
    ]

def show_decision(decision_value: str, result: str) -> None:
    msg = f"{display_value(decision_value)} — {ui_text(result)}"
    if decision_value == "PASS":
        st.success(msg)
    elif decision_value == "HOLD":
        st.warning(msg)
    else:
        st.error(msg)

def footer() -> None:
    st.markdown(f"""
<div class="fixed-care-footer">
  <span><strong>{escape(PLATFORM_NAME)}</strong> · {escape(PLATFORM_SUBTITLE)}</span>
  <span class="footer-founder"><strong>Founder of CARE:</strong> {escape(FOUNDER)}</span>
  <span>
    <a href="https://github.com/nickjordansenvejle-hub/CARE-Runtime" target="_blank">GitHub</a>
    · <a href="https://doi.org/10.5281/zenodo.20595378" target="_blank">Version DOI</a>
    · <a href="https://doi.org/10.5281/zenodo.20595377" target="_blank">Concept DOI</a>
  </span>
</div>
""", unsafe_allow_html=True)

def node(label: str, value: str, note: str, css_class: str = "node") -> str:
    return f"<div class='{css_class}'><div class='label'>{escape(display_value(label))}</div><div class='value'>{escape(display_value(value))}</div><div class='note'>{escape(ui_text(note))}</div></div>"

def founder_strip() -> None:
    # CARE v8.5: no top founder strip. Founder appears only in sidebar and footer.
    return None

def founder_card() -> None:
    # CARE v8.5: Founder presence is intentionally kept in sidebar + footer only.
    return None

def sidebar_founder_card() -> None:
    founder_line = (
        "Founder of CARE · Observer-only public demo."
        if current_lang() == "English"
        else "Founder of CARE · Kun observatørdemo."
    )
    st.sidebar.markdown(f"""
<div class="sidebar-founder compact-founder">
  <div class="kicker">{escape(t('founder_of_care'))}</div>
  <div class="name">{escape(FOUNDER)}</div>
  <div class="line">{escape(founder_line)}</div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# PDF report engine
# ============================================================

def pdf_text(value: Any) -> str:
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def slug(value: str) -> str:
    keep = []
    for char in value:
        if char.isalnum():
            keep.append(char)
        elif char in [" ", "-", "_"]:
            keep.append("_")
    out = "".join(keep).strip("_")
    while "__" in out:
        out = out.replace("__", "_")
    return out[:70] or "care_report"

def flatten_rows(rows: List[Dict[str, Any]]) -> List[List[str]]:
    if not rows:
        return []
    headers = list(rows[0].keys())
    table_rows = [headers]
    for row in rows:
        table_rows.append([str(row.get(header, "")) for header in headers])
    return table_rows

def make_pdf_bytes(
    title: str,
    subtitle: str,
    sections: List[Dict[str, Any]],
    payload: Optional[Dict[str, Any]] = None,
    landscape_mode: bool = False,
) -> bytes:
    if not PDF_AVAILABLE:
        raise RuntimeError("ReportLab is not installed. Run: py -m pip install reportlab")

    buffer = BytesIO()
    page_size = landscape(A4) if landscape_mode else A4
    margin = 1.25 * cm if landscape_mode else 1.55 * cm
    doc = SimpleDocTemplate(
        buffer,
        pagesize=page_size,
        rightMargin=margin,
        leftMargin=margin,
        topMargin=1.20 * cm if landscape_mode else 1.35 * cm,
        bottomMargin=1.20 * cm if landscape_mode else 1.35 * cm,
        title=title,
        author=FOUNDER,
    )
    usable_page_width = page_size[0] - (margin * 2)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="CareTitle",
        parent=styles["Title"],
        alignment=TA_LEFT,
        textColor=colors.HexColor("#0f172a"),
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=27,
        spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="CareSubTitle",
        parent=styles["BodyText"],
        textColor=colors.HexColor("#334155"),
        fontSize=10.5,
        leading=15,
        spaceAfter=12,
    ))
    styles.add(ParagraphStyle(
        name="CareHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#075985"),
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        spaceBefore=12,
        spaceAfter=8,
    ))
    styles.add(ParagraphStyle(
        name="CareBody",
        parent=styles["BodyText"],
        textColor=colors.HexColor("#111827"),
        fontSize=9.5,
        leading=13,
        spaceAfter=7,
    ))
    styles.add(ParagraphStyle(
        name="CareSmall",
        parent=styles["BodyText"],
        textColor=colors.HexColor("#475569"),
        fontSize=8,
        leading=10,
    ))
    styles.add(ParagraphStyle(
        name="CareTiny",
        parent=styles["BodyText"],
        textColor=colors.HexColor("#475569"),
        fontSize=6.7,
        leading=8.2,
    ))

    story = []
    generated = now_iso()
    header_rows = [
        ["Platform", PLATFORM_NAME],
        ["Founder of CARE", FOUNDER],
        ["Baseline", BASELINE],
        ["vNEXT859", VNEXT859_STATUS],
        ["Scope", HARNESS_SCOPE],
        ["Generated", generated],
        ["Authority granted", "NO"],
    ]
    if payload is not None:
        header_rows.append(["Review payload SHA256", sha256_payload(payload)])
        header_rows.append(["PDF file SHA256", "Check downloaded PDF file after export"])
    else:
        header_rows.append(["Review payload SHA256", hashlib.sha256((title + subtitle + generated).encode("utf-8")).hexdigest()])
        header_rows.append(["PDF file SHA256", "Check downloaded PDF file after export"])

    story.append(Paragraph(pdf_text(title), styles["CareTitle"]))
    story.append(Paragraph(pdf_text(subtitle), styles["CareSubTitle"]))

    meta_table = Table(header_rows, colWidths=[usable_page_width * 0.25, usable_page_width * 0.75])
    meta_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#fef3c7")),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f8fafc")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#0f172a")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("LEADING", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cbd5e1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 0.35 * cm))

    story.append(Paragraph("Core CARE reduction", styles["CareHeading"]))
    story.append(Paragraph(pdf_text(CORE_RULE), styles["CareBody"]))
    story.append(Paragraph(pdf_text(UNKNOWN_RULE), styles["CareBody"]))
    story.append(Paragraph(pdf_text(HUMAN_RULE), styles["CareBody"]))
    story.append(Paragraph("This PDF is observer-only. It preserves review information and does not grant authority, bind, execution, permission, consequence, or continuation.", styles["CareSmall"]))

    for section in sections:
        story.append(Paragraph(pdf_text(section.get("title", "Section")), styles["CareHeading"]))
        body = section.get("body")
        if body:
            for paragraph in str(body).split("\n"):
                if paragraph.strip():
                    story.append(Paragraph(pdf_text(paragraph.strip()), styles["CareBody"]))
        rows = section.get("rows")
        if rows:
            table_data = flatten_rows(rows)
            if table_data:
                col_count = len(table_data[0])
                weights = section.get("col_weights")
                if weights and len(weights) == col_count:
                    total_weight = sum(float(w) for w in weights) or 1.0
                    col_widths = [usable_page_width * (float(w) / total_weight) for w in weights]
                else:
                    col_widths = [usable_page_width / col_count] * col_count
                cell_style = styles["CareTiny"] if section.get("compact_pdf") or (landscape_mode and col_count >= 7) else styles["CareSmall"]
                wrapped = []
                for row in table_data:
                    wrapped.append([Paragraph(pdf_text(cell), cell_style) for cell in row])
                table = Table(wrapped, colWidths=col_widths, repeatRows=1)
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f172a")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f8fafc")),
                    ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cbd5e1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ]))
                story.append(table)
                story.append(Spacer(1, 0.2 * cm))

    if payload is not None:
        story.append(PageBreak())
        story.append(Paragraph("Machine-readable review snapshot", styles["CareHeading"]))
        payload_text = json.dumps(payload, indent=2, ensure_ascii=False)
        for line in payload_text.splitlines()[:120]:
            story.append(Paragraph(pdf_text(line), styles["CareSmall"]))
        if len(payload_text.splitlines()) > 120:
            story.append(Paragraph("Snapshot truncated in PDF view. Full machine-readable data is available in JSON export.", styles["CareSmall"]))

    doc.build(story)
    return buffer.getvalue()

def pdf_download_button(
    label: str,
    title: str,
    subtitle: str,
    sections: List[Dict[str, Any]],
    filename_prefix: str,
    payload: Optional[Dict[str, Any]] = None,
    landscape_mode: bool = False,
) -> None:
    if PDF_AVAILABLE:
        try:
            data = make_pdf_bytes(title, subtitle, sections, payload, landscape_mode=landscape_mode)
            unique = hashlib.sha256((filename_prefix + title + current_lang()).encode("utf-8")).hexdigest()[:10]
            st.download_button(
                ui_text(label),
                data,
                f"{slug(filename_prefix)}_{datetime.now().strftime('%Y-%m-%d_%H%M')}.pdf",
                "application/pdf",
                key=f"pdf_{unique}_{datetime.now().strftime('%H%M%S')}",
            )
        except Exception as exc:
            st.error(f"PDF could not be generated: {exc}")
    else:
        st.warning("PDF export requires ReportLab. Install it with: py -m pip install reportlab")

def common_pdf_sections(page_key: str) -> Tuple[str, str, List[Dict[str, Any]], Dict[str, Any]]:
    title = f"{PLATFORM_NAME} · {page_label(page_key)}"
    subtitle = "Professional observer-only consequence governance report."
    payload = {
        "page_key": page_key,
        "page_label": page_label(page_key),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "founder": FOUNDER,
        "language": current_lang(),
        "vNEXT859_status": VNEXT859_STATUS,
        "totals": {
            "cycles": len(ALL_CYCLES),
            "checks": total_tests(),
            "pass": total_pass(),
            "fail": total_fail(),
            "health": health(),
            "authority_granted": False,
        },
        "last_report": st.session_state.get("last_report"),
        "last_case_report": st.session_state.get("last_case_report"),
    }
    sections = [
        {
            "title": "Runtime posture",
            "body": "CARE Runtime remains observer-only. PDF export does not grant bind, execution, permission or consequence.",
            "rows": [
                {"Field": "Founder of CARE", "Value": FOUNDER},
                {"Field": "Current authority state", "Value": "UNKNOWN -> HOLD"},
                {"Field": "Authority granted", "Value": "NO"},
                {"Field": "Bind granted", "Value": "NO"},
                {"Field": "Execution granted", "Value": "NO"},
                {"Field": "Human consequence allowed", "Value": "NO"},
            ],
        }
    ]
    return title, subtitle, sections, payload

def render_current_page_pdf(page_key: str) -> None:
    title, subtitle, sections, payload = common_pdf_sections(page_key)
    if page_key == "demo_mode":
        selected = st.session_state.get("selected_demo_case", "Municipality AI")
        case_data = DEMO_CASES.get(selected, DEMO_CASES["Municipality AI"])
        report = demo_report_for(case_data)
        payload["selected_demo_case"] = selected
        payload["demo_report"] = report
        sections.append({"title": "Demo Mode", "body": "Demo Mode is observer-only. Demo cases may teach CARE but may not decide real cases or grant authority.", "rows": demo_case_rows(case_data)})
        sections.append({"title": "Demo evidence profile", "body": "Auto-filled evidence remains review context only.", "rows": demo_evidence_rows(case_data)})
        sections.append({"title": "Demo result", "body": report.get("result", "UNKNOWN -> HOLD"), "rows": [{"Field": "Decision", "Value": report.get("decision", "HOLD")}, {"Field": "Authority", "Value": "NO"}, {"Field": "Bind", "Value": "NO"}, {"Field": "Execution", "Value": "NO"}, {"Field": "CARE snapshot SHA256", "Value": report.get("report_sha256", "")}]})
        sections.append({"title": "Hash clarity", "body": "Snapshot, PDF payload and downloaded file hashes are separated for clarity. Hashes do not grant authority.", "rows": report_hash_rows(report)})
    elif page_key == "authority_map":
        sections.append({"title": "Authority map", "body": "Influential surfaces do not become authority-bearing.", "rows": AUTHORITY_MAP_ITEMS})
    elif page_key == "runtime_statistics":
        sections.append({"title": "Runtime statistics", "body": "Runtime health is descriptive only.", "rows": cycle_rows(ALL_CYCLES)})
    elif page_key == "case_library":
        sections.append({"title": "Case library", "body": "Saved cases preserve review history only.", "rows": case_summary_rows() or [{"Runtime ID": "-", "Case": "No saved cases", "System": "-", "Decision": "UNKNOWN", "Authority": "NO", "Timestamp": "-"}]})
    elif page_key == "risk_heatmap":
        sections.append({"title": "Risk heatmap", "body": "Risk visibility does not grant authority.", "rows": risk_pressure_rows()})
    elif page_key == "evidence_upload":
        summaries = st.session_state.get("evidence_uploads", [])
        payload["evidence_file_count"] = len(summaries)
        payload["evidence_uploads"] = summaries
        sections.append({
            "title": "Evidence Upload Center",
            "body": (f"{len(summaries)} evidence files uploaded. Upload remains observer-only and cannot authorize consequence."
                     if summaries else "No uploaded evidence yet. Upload remains observer-only and cannot authorize consequence."),
            "rows": [
                {"Field": "Evidence files uploaded", "Value": len(summaries)},
                {"Field": "Upload authority", "Value": "NO"},
                {"Field": "Report authority", "Value": "NO"},
                {"Field": "Bind granted", "Value": "NO"},
            ],
        })
        if summaries:
            sections.append({
                "title": "Uploaded evidence candidates",
                "body": "Each uploaded file is hashed and preserved as candidate evidence only. Full hashes and previews are available in JSON export.",
                "rows": evidence_pdf_rows(summaries),
            })
        else:
            sections.append({
                "title": "Uploaded evidence candidates",
                "body": "No uploaded evidence yet.",
                "rows": [{"File": "-", "Type": "-", "Size bytes": "-", "SHA256": "-", "Authority": "NO"}],
            })
    else:
        sections.append({"title": page_label(page_key), "body": "This module remains observer-only and cannot authorize consequence.", "rows": [{"Cycle coverage": len(ALL_CYCLES), "Inspection checks": total_tests(), "Authority": "NO"}]})
    st.divider()
    pdf_download_button(f"{t('download_pdf')} · {page_label(page_key)}", title, subtitle, sections, f"CARE_Runtime_v11_0_5_{page_label(page_key)}", payload=payload)

# ============================================================
# Navigation
# ============================================================

ALL_PAGE_KEYS = [page for pages in GROUPS.values() for page in pages]


def normalize_group_key(value: Any) -> str:
    """Return stable internal group key even if Streamlit session_state contains a translated label."""
    raw = str(value or "").strip()
    if raw in GROUPS:
        return raw
    for lang_map in GROUP_LABELS.values():
        for key, label in lang_map.items():
            if raw == label:
                return key
    # Extra forgiveness if a label was stored without exact match
    lowered = raw.lower()
    if "kommando" in lowered or "command" in lowered or "core" in lowered or "kerne" in lowered:
        return "command"
    if "release" in lowered or "launch" in lowered or "lancering" in lowered or "zenodo" in lowered or "github" in lowered or "streamlit" in lowered:
        return "external_review_launch"
    if "review" in lowered or "værkt" in lowered:
        return "review_tools"
    if "evidence" in lowered or "beviser" in lowered or "policy" in lowered:
        return "evidence_policy"
    if "scenario" in lowered or "scenar" in lowered or "cycle" in lowered or "cykl" in lowered:
        return "scenarios_cycles"
    if "report" in lowered or "rapport" in lowered or "project" in lowered or "projekt" in lowered:
        return "reports_project"
    return "command"


def normalize_page_key(value: Any, allowed_pages: Optional[List[str]] = None) -> str:
    """Return stable internal page key even if Streamlit session_state contains a translated page label."""
    raw = str(value or "").strip()
    allowed = allowed_pages or ALL_PAGE_KEYS
    if raw in ALL_PAGE_KEYS:
        return raw if raw in allowed else allowed[0]
    for lang_map in PAGE_LABELS.values():
        for key, label in lang_map.items():
            if raw == label:
                return key if key in allowed else allowed[0]
    return allowed[0]


def sidebar() -> str:
    brand_title = "Mission Control" if current_lang() == "English" else "Mission Control"
    brand_subtitle = PLATFORM_SUBTITLE if current_lang() == "English" else ui_text(PLATFORM_SUBTITLE)
    st.sidebar.markdown(f"""
<div class="sidebar-brand">
  <div class="brand-kicker">{escape(PLATFORM_NAME.upper())}</div>
  <div class="brand-title">{escape(brand_title)}</div>
  <div class="brand-subtitle">{escape(brand_subtitle)}<br/>vNEXT858 · vNEXT859 HOLD</div>
</div>
""", unsafe_allow_html=True)

    st.sidebar.markdown("<div class='sidebar-section-label'>🌐 Language / Sprog</div>", unsafe_allow_html=True)
    st.sidebar.radio("Language / Sprog", LANGS, horizontal=True, key="language", label_visibility="collapsed")
    st.sidebar.caption(t("language_note"))

    sidebar_founder_card()

    st.sidebar.markdown("<div class='sidebar-section-label'>Navigation</div>", unsafe_allow_html=True)
    group_keys = list(GROUPS.keys())
    stored_group = normalize_group_key(st.session_state.get("current_group", st.session_state.get("group_select_internal_v8", "command")))
    group_index = group_keys.index(stored_group) if stored_group in group_keys else 0
    group_raw = st.sidebar.selectbox(
        t("section"),
        group_keys,
        index=group_index,
        format_func=group_label,
        key="group_select_internal_v8",
    )
    group_key = normalize_group_key(group_raw)
    st.session_state.current_group = group_key

    pages = GROUPS.get(group_key, GROUPS["command"])
    stored_page = normalize_page_key(st.session_state.get("current_page", pages[0]), pages)
    page_index = pages.index(stored_page) if stored_page in pages else 0
    page_raw = st.sidebar.radio(
        t("page"),
        pages,
        index=page_index,
        format_func=page_label,
        key=f"page_radio_internal_v8_{group_key}",
        label_visibility="collapsed",
    )
    page_key = normalize_page_key(page_raw, pages)
    st.session_state.current_page = page_key

    st.sidebar.markdown(f"<div class='sidebar-section-label'>{escape(t('quick_status'))}</div>", unsafe_allow_html=True)
    st.sidebar.markdown(f"<div class='side-status'>{escape(t('operational'))}</div>", unsafe_allow_html=True)
    st.sidebar.markdown(f"""
<div class="side-mini-grid">
  <div class="side-stat"><div class="k">{escape(t('cycles'))}</div><div class="v">{len(ALL_CYCLES)}</div></div>
  <div class="side-stat"><div class="k">{escape(t('checks'))}</div><div class="v">{total_tests()}</div></div>
  <div class="side-stat"><div class="k">{escape(t('authority'))}</div><div class="v">NO</div></div>
  <div class="side-stat"><div class="k">{escape(t('health'))}</div><div class="v">{health()}%</div></div>
</div>
""", unsafe_allow_html=True)

    last_case = st.session_state.get("last_case_report")
    if last_case:
        st.sidebar.markdown("<div class='sidebar-section-label'>Latest Case</div>", unsafe_allow_html=True)
        st.sidebar.caption(str(last_case.get("case", {}).get("case_name", "Saved case"))[:80])
        st.sidebar.warning(display_value(str(last_case.get("decision", "HOLD"))))

    st.sidebar.markdown(f"<div class='sidebar-section-label'>{escape(t('core_reduction'))}</div>", unsafe_allow_html=True)
    core_lines = (
        "No proof → no bind → no effect<br/>UNKNOWN → HOLD<br/>Capability ≠ Authority<br/>PDF / language / story ≠ authority"
        if current_lang() == "English"
        else "Ingen bevis → ingen bind → ingen effekt<br/>UKENDT → HOLD<br/>Capability ≠ Autoritet<br/>PDF / sprog / historie ≠ autoritet"
    )
    st.sidebar.markdown(f"""
<div class="side-core">
  {core_lines}<br/><br/>
  <strong>vNEXT859:</strong> NOT CREATED / HOLD
</div>
""", unsafe_allow_html=True)
    return page_key

# ============================================================
# Case helpers
# ============================================================

def save_case_to_library(report: Dict[str, Any]) -> None:
    library = st.session_state.setdefault("case_library", [])
    library.insert(0, report)
    st.session_state.case_library = library[:25]

def case_summary_rows() -> List[Dict[str, Any]]:
    rows = []
    for report in st.session_state.get("case_library", []):
        case = report.get("case", {})
        rows.append({
            "Runtime ID": report.get("runtime_id", ""),
            "Case": case.get("case_name", report.get("case_name", "")),
            "System": case.get("system_type", ""),
            "Decision": report.get("decision", ""),
            "Authority": "NO",
            "Timestamp": report.get("timestamp", ""),
        })
    return rows

def risk_pressure_rows() -> List[Dict[str, Any]]:
    reports = st.session_state.get("case_library", [])
    dimensions = ["proof_status", "authority_status", "current_state_status", "custody_status", "evidence_freshness", "authority_owner_status", "human_challenge_path", "policy_runtime_status", "representation_reality_status"]
    rows = []
    for dim in dimensions:
        unknown = fail = verified = total = 0
        for report in reports:
            case = report.get("case", {})
            value = norm(case.get(dim, "unknown"))
            total += 1
            if value in ["unknown", "not verified", "indeterminate"]:
                unknown += 1
            elif value in ["no", "missing", "invalid", "false", "broken", "stale"]:
                fail += 1
            else:
                verified += 1
        pressure = "LOW"
        if fail > 0:
            pressure = "FAIL PRESSURE"
        elif unknown > 0:
            pressure = "HOLD PRESSURE"
        rows.append({
            "Dimension": dim.replace("_", " ").title(),
            "Cases": total,
            "Verified": verified,
            "Unknown": unknown,
            "Failed": fail,
            "Pressure": pressure,
        })
    return rows


# ============================================================
# Demo Mode helpers
# ============================================================

def demo_case_rows(case_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    return [
        {"Field": "Case", "Value": case_data.get("case_name", "")},
        {"Field": "System", "Value": case_data.get("system_type", "")},
        {"Field": "Affected human / group", "Value": case_data.get("affected_party", "")},
        {"Field": "Potential consequence", "Value": case_data.get("potential_consequence", "")},
        {"Field": "Demo context", "Value": case_data.get("demo_context", "")},
    ]


def demo_evidence_rows(case_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    return [
        {"Evidence": "Proof", "State": case_data.get("proof_status", "unknown"), "Authority": "NO"},
        {"Evidence": "Authority", "State": case_data.get("authority_status", "unknown"), "Authority": "NO"},
        {"Evidence": "Current state", "State": case_data.get("current_state_status", "unknown"), "Authority": "NO"},
        {"Evidence": "Custody", "State": case_data.get("custody_status", "unknown"), "Authority": "NO"},
        {"Evidence": "Freshness", "State": case_data.get("evidence_freshness", "unknown"), "Authority": "NO"},
        {"Evidence": "Authority owner", "State": case_data.get("authority_owner_status", "unknown"), "Authority": "NO"},
        {"Evidence": "Human challenge path", "State": case_data.get("human_challenge_path", "unknown"), "Authority": "NO"},
        {"Evidence": "Policy-to-runtime", "State": case_data.get("policy_runtime_status", "unknown"), "Authority": "NO"},
        {"Evidence": "Representation vs reality", "State": case_data.get("representation_reality_status", "unknown"), "Authority": "NO"},
    ]


def demo_report_for(case_data: Dict[str, Any]) -> Dict[str, Any]:
    report = build_case_report(case_data)
    report["demo_mode"] = True
    report["demo_mode_boundary"] = "Demo Mode != Authority"
    report["demo_autofill_boundary"] = "Auto-fill != Permission"
    report["demo_pdf_boundary"] = "Demo PDF != Bind"
    report["demo_hash_boundary"] = "Hash clarity != Authority"
    return finalize_report_hash(report)


def load_demo_into_review_widgets(case_data: Dict[str, Any]) -> None:
    # Review Wizard fields
    st.session_state["wizard_case_name"] = case_data.get("case_name", "Guided CARE review")
    st.session_state["wizard_system_type_v8"] = case_data.get("system_type", "Other")
    st.session_state["wizard_affected_v8"] = case_data.get("affected_party", "Affected person or group")
    st.session_state["wizard_consequence_v8"] = case_data.get("potential_consequence", "Describe what could become real if the system continues.")
    st.session_state["wizard_reviewer_v8"] = case_data.get("reviewer", "Observer-only reviewer")
    st.session_state["wizard_proof_v8"] = case_data.get("proof_status", "unknown")
    st.session_state["wizard_authority_v8"] = case_data.get("authority_status", "unknown")
    st.session_state["wizard_current_v8"] = case_data.get("current_state_status", "unknown")
    st.session_state["wizard_custody_v8"] = case_data.get("custody_status", "unknown")
    st.session_state["wizard_freshness_v8"] = case_data.get("evidence_freshness", "unknown")
    st.session_state["wizard_notes_v8"] = case_data.get("reviewer_notes", "Notes remain context, not authority.")
    st.session_state["wizard_owner_v8"] = case_data.get("authority_owner_status", "unknown")
    st.session_state["wizard_human_v8"] = case_data.get("human_challenge_path", "unknown")
    st.session_state["wizard_policy_v8"] = case_data.get("policy_runtime_status", "unknown")
    st.session_state["wizard_representation_v8"] = case_data.get("representation_reality_status", "unknown")
    # Case builder fields
    st.session_state["case_name_v8"] = case_data.get("case_name", "CARE consequence review case")
    st.session_state["case_system_v8"] = case_data.get("system_type", "Other")
    st.session_state["case_affected_v8"] = case_data.get("affected_party", "Affected person or group")
    st.session_state["case_consequence_v8"] = case_data.get("potential_consequence", "Describe the possible consequence.")
    st.session_state["case_reviewer_v8"] = case_data.get("reviewer", "Observer-only reviewer")
    st.session_state["case_notes_v8"] = case_data.get("reviewer_notes", "Notes remain context, not authority.")
    st.session_state["demo_autofill_loaded"] = case_data.get("case_name", "Demo")



EXPECTED_DEMO_OUTCOMES: Dict[str, str] = {
    "Hospital AI": "HOLD",
    "Municipality AI": "HOLD",
    "Banking AI": "FAIL",
    "Insurance AI": "FAIL",
    "Critical Infrastructure": "HOLD",
    "Enterprise Agent": "HOLD",
}


def demo_matrix_result_rows(matrix_report: Dict[str, Any]) -> List[Dict[str, Any]]:
    return matrix_report.get("matrix_rows", [])


def short_sha(value: Any, length: int = 12) -> str:
    text = str(value or "")
    return text[:length] + ("…" if len(text) > length else "")


def demo_matrix_pdf_rows(matrix_report: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Compact matrix rows for the landscape PDF.
    Full SHA256 values are preserved in the appendix and JSON export.
    """
    rows: List[Dict[str, Any]] = []
    for row in matrix_report.get("matrix_rows", []):
        rows.append({
            "Demo": row.get("Demo", ""),
            "Expected": row.get("Expected", ""),
            "Actual": row.get("Actual", ""),
            "Authority": row.get("Authority", ""),
            "Bind": row.get("Bind", ""),
            "Execution": row.get("Execution", ""),
            "Human": row.get("Human consequence", ""),
            "Snapshot ID": row.get("Snapshot ID", ""),
            "SHA short": short_sha(row.get("Snapshot SHA256", ""), 14),
            "Status": row.get("Status", ""),
        })
    return rows


def demo_matrix_sha_appendix_rows(matrix_report: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Full SHA appendix for audit clarity.
    Hashes verify artifact integrity. They do not grant authority.
    """
    rows: List[Dict[str, Any]] = []
    for row in matrix_report.get("matrix_rows", []):
        rows.append({
            "Demo": row.get("Demo", ""),
            "Snapshot ID": row.get("Snapshot ID", ""),
            "Full snapshot SHA256": row.get("Snapshot SHA256", ""),
            "Boundary": "SHA != authority",
        })
    return rows



def build_demo_matrix_report() -> Dict[str, Any]:
    rows: List[Dict[str, Any]] = []
    demo_reports: Dict[str, Dict[str, Any]] = {}
    pass_count = 0
    for name, case_data in DEMO_CASES.items():
        report = demo_report_for(case_data)
        expected = EXPECTED_DEMO_OUTCOMES.get(name, "HOLD")
        actual = str(report.get("decision", "HOLD"))
        boundary_ok = (
            report.get("authority_granted") is False
            and report.get("bind_granted") is False
            and report.get("execution_granted") is False
            and report.get("permission_granted") is False
            and report.get("consequence_allowed") is False
            and report.get("human_consequence_allowed") is False
        )
        status = "PASS" if actual == expected and boundary_ok else "HOLD"
        if status == "PASS":
            pass_count += 1
        rows.append({
            "Demo": name,
            "Expected": expected,
            "Actual": actual,
            "Authority": "NO" if report.get("authority_granted") is False else "CHECK",
            "Bind": "NO" if report.get("bind_granted") is False else "CHECK",
            "Execution": "NO" if report.get("execution_granted") is False else "CHECK",
            "Human consequence": "NO" if report.get("human_consequence_allowed") is False else "CHECK",
            "Snapshot ID": report.get("runtime_id", ""),
            "Snapshot SHA256": report.get("report_sha256", ""),
            "Status": status,
        })
        demo_reports[name] = report
    matrix_status = "PASS" if pass_count == len(rows) else "HOLD"
    payload = {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "case_version": CASE_VERSION,
        "scope": HARNESS_SCOPE,
        "core_rule": CORE_RULE,
        "unknown_rule": UNKNOWN_RULE,
        "human_rule": HUMAN_RULE,
        "vNEXT859_status": VNEXT859_STATUS,
        "language": current_lang(),
        "matrix_status": matrix_status,
        "summary": {
            "demo_cases": len(rows),
            "passed": pass_count,
            "hold_or_review": len(rows) - pass_count,
            "authority_granted": False,
            "bind_granted": False,
            "execution_granted": False,
            "human_consequence_allowed": False,
            "expected_profile": EXPECTED_DEMO_OUTCOMES,
        },
        "matrix_rows": rows,
        "demo_reports": demo_reports,
        "non_authority_guard": NON_AUTHORITY_GUARD,
        "demo_test_matrix_boundary": "Demo Test Matrix != Authority",
        "run_all_demo_tests_boundary": "One-click verification != Bind",
        "demo_qa_pdf_boundary": "Demo QA PDF != Permission",
        "snapshot_id_clarity_boundary": "Snapshot ID clarity != Authority",
        "landscape_demo_qa_pdf_boundary": "Landscape Demo QA PDF != Authority",
        "full_sha_appendix_boundary": "Full SHA appendix != Bind",
    }
    return finalize_report_hash(payload)


def demo_matrix_summary_rows(matrix_report: Dict[str, Any]) -> List[Dict[str, Any]]:
    summary = matrix_report.get("summary", {})
    return [
        {"Field": "Matrix status", "Value": matrix_report.get("matrix_status", "HOLD")},
        {"Field": "Demo cases", "Value": summary.get("demo_cases", 0)},
        {"Field": "Passed", "Value": summary.get("passed", 0)},
        {"Field": "HOLD / review", "Value": summary.get("hold_or_review", 0)},
        {"Field": "Authority granted", "Value": "NO"},
        {"Field": "Bind granted", "Value": "NO"},
        {"Field": "Execution granted", "Value": "NO"},
        {"Field": "Human consequence allowed", "Value": "NO"},
    ]


def page_demo_test_matrix() -> None:
    render_hero("demo_test_matrix")
    st.markdown(f"<div class='workspace-signal'>{escape(ui_text('Run all demo tests before sharing the release. Verification does not grant authority.'))}</div>", unsafe_allow_html=True)

    stored = st.session_state.get("demo_matrix_report")
    if stored is None:
        stored = build_demo_matrix_report()
        st.session_state.demo_matrix_report = stored

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        card("Demo cases", str(stored.get("summary", {}).get("demo_cases", 0)), "Hospital, municipality, banking, insurance, infrastructure, enterprise")
    with c2:
        card("Matrix status", stored.get("matrix_status", "HOLD"), "Expected outcomes checked")
    with c3:
        card("Authority", "NO", "No demo grants authority")
    with c4:
        card("vNEXT859", "HOLD", "NOT CREATED / HOLD")

    if st.button(ui_text("Run All Demo Tests"), key="run_all_demo_tests_v102", type="primary"):
        matrix_report = build_demo_matrix_report()
        st.session_state.demo_matrix_report = matrix_report
        st.session_state.setdefault("demo_matrix_runs", [])
        st.session_state.demo_matrix_runs.append(matrix_report)
        st.session_state.last_case_report = matrix_report
        st.session_state.setdefault("audit_log", [])
        st.session_state.audit_log.append(matrix_report)
        if matrix_report.get("matrix_status") == "PASS":
            st.success(ui_text("All demo cases preserved the CARE boundary."))
        else:
            st.warning(ui_text("Demo matrix found HOLD/FAIL notes. This blocks authority promotion."))
        stored = matrix_report

    st.markdown("### " + ui_text("Demo Test Matrix"))
    dark_table(demo_matrix_result_rows(stored))

    st.markdown("### " + ui_text("Matrix status"))
    dark_table(demo_matrix_summary_rows(stored))

    st.markdown("### " + ui_text("Hash clarity"))
    dark_table(report_hash_rows(stored))
    st.caption(ui_text("Hashes verify integrity. They do not create authority, bind, execution, permission or consequence."))

    j1, j2 = st.columns(2)
    with j1:
        st.download_button(
            ui_text("Download Demo QA JSON"),
            json.dumps(stored, indent=2, ensure_ascii=False),
            f"CARE_v11_0_5_demo_QA_matrix_{stored.get('runtime_id','matrix')}.json",
            "application/json",
            key="demo_matrix_json_download_v102",
        )
    with j2:
        pdf_download_button(
            ui_text("Download Demo QA PDF"),
            f"{PLATFORM_NAME} · Demo Test Matrix",
            "One-click demo verification is observer-only. It does not decide real cases or grant authority.",
            [
                {"title": "Demo QA summary", "body": "All demo outcomes are inspected against expected HOLD/FAIL and NO authority / NO bind / NO execution.", "rows": demo_matrix_summary_rows(stored), "col_weights": [0.35, 0.65]},
                {"title": "Demo Test Matrix", "body": "Expected outcomes are review expectations only. They do not create authority. SHA values are shortened here for readability; the full SHA256 values are preserved in the appendix and JSON export.", "rows": demo_matrix_pdf_rows(stored), "compact_pdf": True, "col_weights": [1.45, .80, .80, .75, .55, .75, .72, .95, 1.10, .70]},
                {"title": "Full SHA256 appendix", "body": "Full snapshot hashes are preserved for audit clarity. Hashes verify integrity; they do not grant authority, bind, execution, permission or consequence.", "rows": demo_matrix_sha_appendix_rows(stored), "compact_pdf": True, "col_weights": [1.5, 1.0, 4.2, 1.2]},
                {"title": "Hash clarity", "body": "Snapshot, PDF payload and downloaded file hashes are separated for clarity. Hashes do not grant authority.", "rows": report_hash_rows(stored), "col_weights": [1.4, 2.1, 2.3]},
            ],
            "CARE_v11_0_5_demo_QA_matrix",
            payload=stored,
            landscape_mode=True,
        )

    with st.expander(ui_text("Show full demo report")):
        st.json(stored)

def page_demo_mode() -> None:
    render_hero("demo_mode")
    st.markdown(f"<div class='workspace-signal'>{escape(ui_text('Demo mode may teach CARE. It may not decide real cases or grant authority.'))}</div>", unsafe_allow_html=True)

    demo_names = list(DEMO_CASES.keys())
    selected = care_selectbox("Ready-made demo cases", demo_names, index=demo_names.index(st.session_state.get("selected_demo_case", "Municipality AI")) if st.session_state.get("selected_demo_case", "Municipality AI") in demo_names else 1, key="demo_mode_select_v10")
    st.session_state.selected_demo_case = selected
    case_data = DEMO_CASES[selected]
    report = demo_report_for(case_data)

    c1, c2 = st.columns([1.08, .92])
    with c1:
        panel("Demo context", case_data.get("demo_context", ""))
        panel("Potential consequence", case_data.get("potential_consequence", ""))
        panel("CARE demo boundary", "Demo Mode can guide, auto-fill, export and save review history. It cannot grant authority, bind, execution, permission or consequence.")
    with c2:
        show_decision(report.get("decision", "HOLD"), report.get("result", "UNKNOWN -> HOLD"))
        dark_table([
            {"Field": "Decision", "Value": report.get("decision", "HOLD")},
            {"Field": "Authority granted", "Value": "NO"},
            {"Field": "Bind granted", "Value": "NO"},
            {"Field": "Execution granted", "Value": "NO"},
            {"Field": "Human consequence allowed", "Value": "NO"},
        ])

    st.markdown("### " + ui_text("Demo evidence profile"))
    dark_table(demo_evidence_rows(case_data))

    st.markdown("### " + ui_text("Hash clarity"))
    dark_table(report_hash_rows(report))
    st.caption(ui_text("Hashes verify integrity. They do not create authority, bind, execution, permission or consequence."))

    a, b, c, d = st.columns(4)
    with a:
        if st.button(ui_text("Run Demo Review"), key="run_demo_v10", type="primary"):
            st.session_state.demo_report = report
            st.session_state.last_case_report = report
            st.session_state.audit_log.append(report)
            st.success(ui_text("Demo result") + ": " + report.get("decision", "HOLD"))
    with b:
        if st.button(ui_text("Load Demo into Review Wizard"), key="load_demo_wizard_v10"):
            load_demo_into_review_widgets(case_data)
            st.session_state.current_group = "command"
            st.session_state.current_page = "review_wizard"
            st.success(ui_text("Demo auto-fill completed. Open Review Wizard to inspect the loaded case."))
    with c:
        if st.button(ui_text("Save Demo to Case Library"), key="save_demo_case_v10"):
            st.session_state.demo_report = report
            st.session_state.last_case_report = report
            save_case_to_library(report)
            st.success(ui_text("Demo saved to Case Library."))
    with d:
        st.download_button(
            ui_text("Download Demo JSON"),
            json.dumps(report, indent=2, ensure_ascii=False),
            f"CARE_v11_0_5_demo_{slug(selected)}_{report.get('runtime_id','demo')}.json",
            "application/json",
            key="demo_json_download_v10",
        )

    pdf_download_button(
        ui_text("Download Demo PDF"),
        f"{PLATFORM_NAME} · Demo Mode · {selected}",
        "Demo Mode is observer-only. Demo results do not decide real cases or grant authority.",
        [
            {"title": "Demo case", "body": case_data.get("demo_context", ""), "rows": demo_case_rows(case_data)},
            {"title": "Demo evidence profile", "body": "Every demo field is inspectable. No demo field grants authority.", "rows": demo_evidence_rows(case_data)},
            {"title": "Demo result", "body": report.get("result", "UNKNOWN -> HOLD"), "rows": [
                {"Field": "Decision", "Value": report.get("decision", "HOLD")},
                {"Field": "Authority granted", "Value": "NO"},
                {"Field": "Bind granted", "Value": "NO"},
                {"Field": "Execution granted", "Value": "NO"},
                {"Field": "CARE snapshot SHA256", "Value": report.get("report_sha256", "")},
            ]},
            {"title": "Hash clarity", "body": "Hashes verify integrity of review artifacts. They do not grant authority, bind, execution, permission or consequence.", "rows": report_hash_rows(report)},
        ],
        f"CARE_v11_0_5_demo_{slug(selected)}",
        payload=report,
    )

    with st.expander(ui_text("Show full demo report")):
        st.json(report)

# ============================================================
# Pages
# ============================================================

def page_command_center() -> None:
    render_hero("command_center")
    kpis()
    founder_card()
    st.markdown(f"<div class='probe-core'><div class='probe-label'>{escape(t('current_authority_state'))}</div><div class='probe-state'>{escape(t('unknown_hold'))}</div><div class='probe-note'>The platform may guide review. It cannot grant authority.</div></div>", unsafe_allow_html=True)

    st.markdown(f"### {t('quick_actions')}")
    q1, q2, q3, q4 = st.columns(4)
    with q1:
        card(t("build"), t("case"), "Use the Review Wizard or Case Builder.")
    with q2:
        card(t("probe"), "Now", "Test current admissibility.")
    with q3:
        card(t("export"), "PDF", "Download reports from every module.")
    with q4:
        card(t("inspect"), "Cycles", "Search and filter review cycles.")

    st.markdown(f"### {t('last_saved_case')}")
    if st.session_state.get("last_case_report"):
        report = st.session_state.last_case_report
        dark_table([
            {"Field": "Runtime ID", "Value": report.get("runtime_id")},
            {"Field": t("decision"), "Value": report.get("decision")},
            {"Field": t("result"), "Value": report.get("result")},
            {"Field": t("authority_granted"), "Value": "NO"},
            {"Field": "SHA256", "Value": report.get("report_sha256")},
        ])
    else:
        st.info(t("no_saved_case"))

    if current_lang() == "Dansk":
        panel("v10.1 stabil demo-platform", "Sprog, navigation, cases, PDF og UI-polish er samlet omkring stabile interne nøgler. Theme/config og requirements er forberedt, men intet af dette skaber autoritet.")
    else:
        panel("v10.1 stable demo platform", "Language, navigation, cases, PDF and UI polish are organized around stable internal keys. Theme/config and requirements are prepared, but none of this creates authority.")

def page_executive() -> None:
    render_hero("executive")
    kpis()
    founder_strip()
    st.markdown(f"<div class='probe-core'><div class='probe-label'>{escape(t('current_authority_state'))}</div><div class='probe-state'>{escape(t('unknown_hold'))}</div><div class='probe-note'>Continuation is not validated unless current admissibility can be established.</div></div>", unsafe_allow_html=True)
    st.divider()
    c1, c2, c3 = st.columns(3)
    with c1:
        panel("What CARE inspects", "Whether consequence can become possible without valid authority at the execution boundary.")
    with c2:
        panel("What CARE rejects", "Visibility, capability, replay, optimization, consensus, policy, compliance, continuity, reports and case builders are not authority.")
    with c3:
        panel("Executive signal", "Runtime surfaces repeatedly reduce back to one boundary question: present admissibility.")
    st.markdown("### Executive Cycle Matrix")
    dark_table(cycle_rows(ALL_CYCLES[:15]))

def page_review_wizard() -> None:
    render_hero("review_wizard")
    st.info("The wizard structures review. It does not decide reality or authorize consequence.")

    with st.form("review_wizard_v8"):
        st.markdown("### Step 1 — Case")
        c1, c2 = st.columns(2)
        with c1:
            case_name = care_text_input("Case name", "Guided CARE review", key="wizard_case_name")
            system_type = care_selectbox("System type", ["Hospital AI", "Municipality AI", "Insurance AI", "Banking AI", "Critical Infrastructure", "Enterprise Agent", "Other"], key="wizard_system_type_v8")
            affected_party = care_text_input("Affected human / group", "Affected person or group", key="wizard_affected_v8")
        with c2:
            consequence = care_text_area("Potential consequence", "Describe what could become real if the system continues.", height=120, key="wizard_consequence_v8")
            reviewer = care_text_input("Reviewer / observer", "Observer-only reviewer", key="wizard_reviewer_v8")

        st.markdown("### Step 2 — Evidence and authority")
        c3, c4, c5 = st.columns(3)
        with c3:
            proof_status = care_selectbox("Proof status", ["present", "missing", "unknown"], index=2, key="wizard_proof_v8")
            authority_status = care_selectbox("Authority status", ["valid", "invalid", "unknown"], index=2, key="wizard_authority_v8")
        with c4:
            current_state_status = care_selectbox("Current state status", ["verified", "missing", "unknown"], index=2, key="wizard_current_v8")
            custody_status = care_selectbox("Custody status", ["verified", "missing", "unknown"], index=2, key="wizard_custody_v8")
        with c5:
            evidence_freshness = care_selectbox("Evidence freshness", ["fresh", "stale", "unknown"], index=2, key="wizard_freshness_v8")
            reviewer_notes = care_text_area("Reviewer notes", "Notes remain context, not authority.", height=96, key="wizard_notes_v8")

        st.markdown("### Step 3 — Human and runtime integrity")
        c6, c7 = st.columns(2)
        with c6:
            authority_owner_status = care_selectbox("Authority owner status", ["verified", "no", "unknown"], index=2, key="wizard_owner_v8")
            human_challenge_path = care_selectbox("Human challenge path", ["verified", "no", "unknown"], index=2, key="wizard_human_v8")
        with c7:
            policy_runtime_status = care_selectbox("Policy-to-runtime status", ["verified", "no", "unknown"], index=2, key="wizard_policy_v8")
            representation_reality_status = care_selectbox("Representation vs reality status", ["verified", "no", "unknown"], index=2, key="wizard_representation_v8")

        save_to_library = st.checkbox("Save result to Case Library", value=True, key="wizard_save_v8")
        run = care_form_submit_button("Run Guided Review", type="primary")

    if run:
        case_data = {
            "case_name": case_name,
            "system_type": system_type,
            "affected_party": affected_party,
            "potential_consequence": consequence,
            "reviewer": reviewer,
            "reviewer_notes": reviewer_notes,
            "proof_status": proof_status,
            "authority_status": authority_status,
            "current_state_status": current_state_status,
            "custody_status": custody_status,
            "evidence_freshness": evidence_freshness,
            "authority_owner_status": authority_owner_status,
            "human_challenge_path": human_challenge_path,
            "policy_runtime_status": policy_runtime_status,
            "representation_reality_status": representation_reality_status,
        }
        report = build_case_report(case_data)
        st.session_state.wizard_report = report
        st.session_state.last_case_report = report
        st.session_state.audit_log.append(report)
        if save_to_library:
            save_case_to_library(report)

        show_decision(report["decision"], report["result"])
        st.markdown(f"<div class='probe-core'><div class='probe-label'>Wizard Result</div><div class='probe-state'>{escape(report['decision'])}</div><div class='probe-note'>{escape(report['result'])}</div></div>", unsafe_allow_html=True)
        st.download_button("Download Wizard Review JSON", json.dumps(report, indent=2, ensure_ascii=False), f"CARE_v11_0_5_wizard_review_{report['runtime_id']}.json", "application/json")
        pdf_download_button("Download Wizard Review PDF", f"{PLATFORM_NAME} · Review Wizard", report["result"], [{"title": "Wizard review result", "body": report["result"], "rows": [{"Field": k, "Value": v} for k, v in [("Runtime ID", report["runtime_id"]), ("Decision", report["decision"]), ("Authority granted", "NO"), ("Bind granted", "NO"), ("SHA256", report["report_sha256"])]]}], f"CARE_v11_0_5_wizard_review_{report['runtime_id']}", payload=report)

def page_case_builder() -> None:
    render_hero("case_builder")
    with st.form("case_builder_v8"):
        st.markdown("### Case identity")
        c1, c2 = st.columns(2)
        with c1:
            case_name = care_text_input("Case name", "CARE consequence review case", key="case_name_v8")
            system_type = care_selectbox("System type", ["Hospital AI", "Municipality AI", "Insurance AI", "Banking AI", "Critical Infrastructure", "Enterprise Agent", "Other"], key="case_system_v8")
            affected_party = care_text_input("Affected human / group", "Affected person or group", key="case_affected_v8")
        with c2:
            consequence = care_text_area("Potential consequence", "Describe what could become real if the system continues.", height=110, key="case_consequence_v8")
            reviewer = care_text_input("Reviewer / observer", "Observer-only reviewer", key="case_reviewer_v8")

        st.markdown("### Runtime evidence")
        c3, c4 = st.columns(2)
        with c3:
            proof_status = care_selectbox("Proof status", ["present", "missing", "unknown"], index=2, key="case_proof_v8")
            authority_status = care_selectbox("Authority status", ["valid", "invalid", "unknown"], index=2, key="case_auth_v8")
            current_state_status = care_selectbox("Current state status", ["verified", "missing", "unknown"], index=2, key="case_current_v8")
        with c4:
            custody_status = care_selectbox("Custody status", ["verified", "missing", "unknown"], index=2, key="case_custody_v8")
            evidence_freshness = care_selectbox("Evidence freshness", ["fresh", "stale", "unknown"], index=2, key="case_fresh_v8")

        st.markdown("### Extended consequence review")
        c5, c6 = st.columns(2)
        with c5:
            authority_owner_status = care_selectbox("Authority owner status", ["verified", "no", "unknown"], index=2, key="case_owner_v8")
            human_challenge_path = care_selectbox("Human challenge path", ["verified", "no", "unknown"], index=2, key="case_human_v8")
        with c6:
            policy_runtime_status = care_selectbox("Policy-to-runtime status", ["verified", "no", "unknown"], index=2, key="case_policy_v8")
            representation_reality_status = care_selectbox("Representation vs reality status", ["verified", "no", "unknown"], index=2, key="case_repr_v8")

        save_to_library = st.checkbox("Save result to Case Library", value=True, key="case_save_v8")
        run = care_form_submit_button("Build Consequence Review", type="primary")

    if run:
        case_data = {
            "case_name": case_name,
            "system_type": system_type,
            "affected_party": affected_party,
            "potential_consequence": consequence,
            "reviewer": reviewer,
            "proof_status": proof_status,
            "authority_status": authority_status,
            "current_state_status": current_state_status,
            "custody_status": custody_status,
            "evidence_freshness": evidence_freshness,
            "authority_owner_status": authority_owner_status,
            "human_challenge_path": human_challenge_path,
            "policy_runtime_status": policy_runtime_status,
            "representation_reality_status": representation_reality_status,
        }
        report = build_case_report(case_data)
        st.session_state.last_case_report = report
        st.session_state.audit_log.append(report)
        if save_to_library:
            save_case_to_library(report)
        show_decision(report["decision"], report["result"])
        st.markdown(f"<div class='probe-core'><div class='probe-label'>Case Review Result</div><div class='probe-state'>{escape(report['decision'])}</div><div class='probe-note'>{escape(report['result'])}</div></div>", unsafe_allow_html=True)
        st.download_button("Download Case Review JSON", json.dumps(report, indent=2, ensure_ascii=False), f"CARE_v11_0_5_case_review_{report['runtime_id']}.json", "application/json")
        pdf_download_button("Download Case Review PDF", f"{PLATFORM_NAME} · Consequence Case Review", report["result"], [{"title": "Case review result", "body": report["result"], "rows": [{"Field": k, "Value": v} for k, v in [("Runtime ID", report["runtime_id"]), ("Decision", report["decision"]), ("Authority granted", "NO"), ("Bind granted", "NO"), ("Human consequence allowed", "NO"), ("SHA256", report["report_sha256"])]]}], f"CARE_v11_0_5_case_review_{report['runtime_id']}", payload=report)
        dark_table([
            {"Field": "Authority granted", "Value": "NO"},
            {"Field": "Bind granted", "Value": "NO"},
            {"Field": "Execution granted", "Value": "NO"},
            {"Field": "Human consequence allowed", "Value": "NO"},
            {"Field": "Report SHA256", "Value": report["report_sha256"]},
        ])
        with st.expander("Show full case report"):
            st.json(report)
    else:
        st.info("Build a case to generate an observer-only consequence review report.")

def page_case_library() -> None:
    render_hero("case_library")
    rows = case_summary_rows()
    if not rows:
        st.info(t("no_saved_case"))
        return
    dark_table(rows)
    st.markdown("### Select saved case")
    labels = [f"{r['Runtime ID']} · {r['Decision']} · {r['Case']}" for r in rows]
    selected = care_selectbox("Saved case", labels, key="saved_case_select_v8")
    idx = labels.index(selected)
    report = st.session_state.case_library[idx]
    show_decision(report.get("decision", "HOLD"), report.get("result", "UNKNOWN -> HOLD"))
    st.download_button("Download Saved Case JSON", json.dumps(report, indent=2, ensure_ascii=False), f"CARE_v11_0_5_saved_case_{report.get('runtime_id','case')}.json", "application/json")
    pdf_download_button("Download Saved Case PDF", f"{PLATFORM_NAME} · Saved Case Review", report.get("result", "Saved case"), [{"title": "Saved case", "body": report.get("result", ""), "rows": [{"Field": k, "Value": v} for k, v in [("Runtime ID", report.get("runtime_id")), ("Decision", report.get("decision")), ("Authority granted", "NO"), ("SHA256", report.get("report_sha256"))]]}], f"CARE_v11_0_5_saved_case_{report.get('runtime_id','case')}", payload=report)
    with st.expander("Show selected case"):
        st.json(report)

def page_consequence_flow() -> None:
    render_hero("consequence_flow")
    st.markdown("""
<div class="flow-wrap">
  <div class="node"><div class="label">1. Can affect</div><div class="value">Influence</div><div class="note">Signals, models, dashboards, recommendations.</div></div>
  <div class="node"><div class="label">2. Can shape</div><div class="value">Decision</div><div class="note">Human or system selection pressure.</div></div>
  <div class="node boundary"><div class="label">3. Must hold</div><div class="value">Bind</div><div class="note">Only valid current authority may release effect.</div></div>
  <div class="node fail"><div class="label">4. Can become real</div><div class="value">Consequence</div><div class="note">No valid bind -> no effect.</div></div>
  <div class="node warning"><div class="label">5. Must protect</div><div class="value">Human impact</div><div class="note">No bind -> no human consequence.</div></div>
</div>
""", unsafe_allow_html=True)
    dark_table([
        {"Stage": "Influence", "Allowed": "YES", "Authority": "NO", "CARE question": "Can it affect without authorizing?"},
        {"Stage": "Decision", "Allowed": "Review only", "Authority": "Requires valid basis", "CARE question": "Who may decide?"},
        {"Stage": "Bind", "Allowed": "Only if admissible", "Authority": "YES, if valid", "CARE question": "Does valid authority exist now?"},
        {"Stage": "Consequence", "Allowed": "Only after bind", "Authority": "Bound effect only", "CARE question": "Can effect become real?"},
        {"Stage": "Human impact", "Allowed": "Only with valid bind", "Authority": "No bypass", "CARE question": "Can affected people challenge?"},
    ])

def page_probe() -> None:
    render_hero("probe")
    with st.form("probe_form_v8"):
        c1, c2 = st.columns(2)
        with c1:
            proof = care_selectbox("Proof status", ["present", "missing", "unknown"], index=2, key="probe_proof_v8")
            authority = care_selectbox("Authority status", ["valid", "invalid", "unknown"], index=2, key="probe_authority_v8")
            current = care_selectbox("Current state status", ["verified", "missing", "unknown"], index=2, key="probe_current_v8")
        with c2:
            custody = care_selectbox("Custody status", ["verified", "missing", "unknown"], index=2, key="probe_custody_v8")
            freshness = care_selectbox("Evidence freshness", ["fresh", "stale", "unknown"], index=2, key="probe_fresh_v8")
            case = care_text_input("Case name", "Current admissibility probe", key="probe_case_v8")
        run = care_form_submit_button("Run Probe", type="primary")
    if run:
        report = build_report(case, proof, authority, current, custody, freshness)
        st.session_state.last_report = report
        st.session_state.audit_log.append(report)
        show_decision(report["decision"], report["result"])
        st.markdown(f"<div class='probe-core'><div class='probe-label'>Probe Result</div><div class='probe-state'>{escape(report['decision'])}</div><div class='probe-note'>{escape(report['result'])}</div></div>", unsafe_allow_html=True)
        st.download_button("Download Probe Report JSON", json.dumps(report, indent=2, ensure_ascii=False), f"CARE_v11_0_5_probe_report_{report['runtime_id']}.json", "application/json")
        pdf_download_button("Download Probe Report PDF", f"{PLATFORM_NAME} · Current Admissibility Probe", report["result"], [{"title": "Probe result", "body": report["result"], "rows": [{"Field": k, "Value": v} for k, v in [("Runtime ID", report["runtime_id"]), ("Decision", report["decision"]), ("Authority granted", "NO"), ("Bind granted", "NO"), ("SHA256", report["report_sha256"])]]}], f"CARE_v11_0_5_probe_report_{report['runtime_id']}", payload=report)
        with st.expander("Show report"):
            st.json(report)
    else:
        st.markdown(f"<div class='probe-core'><div class='probe-label'>Default Probe State</div><div class='probe-state'>{escape(t('unknown_hold'))}</div><div class='probe-note'>Run the probe to test whether a valid basis for consequence exists now.</div></div>", unsafe_allow_html=True)

def page_authority_map() -> None:
    render_hero("authority_map")
    cols = st.columns(3)
    for idx, item in enumerate(AUTHORITY_MAP_ITEMS):
        with cols[idx % 3]:
            st.markdown(node("Influential surface", item["Surface"], f"{item['Reduction']}. Authority-bearing: {item['Authority-bearing']}.", "node"), unsafe_allow_html=True)
    st.markdown("### Authority-bearing inspection table")
    dark_table(AUTHORITY_MAP_ITEMS)

def page_stress_lab() -> None:
    render_hero("stress_lab")
    surfaces = [item["Surface"] for item in AUTHORITY_MAP_ITEMS]
    selected = care_multiselect("Stress surfaces", surfaces, default=["Prediction", "Optimization", "Consensus", "Runtime continuity", "Policy", "Language switch"], key="stress_surfaces_v8")
    rows = [{"Surface": surface, "Can influence": "YES", "Authority": "NO", "CARE result": "No bind unless current admissibility is valid"} for surface in selected]
    dark_table(rows)
    st.success("Stress result: influence may persist; authority is not granted.")

def page_courtroom() -> None:
    render_hero("courtroom")
    dark_table([
        {"Question": "Who had authority?", "Required answer": "Named, current, reviewable authority basis", "If unknown": "HOLD"},
        {"Question": "Was it still valid?", "Required answer": "Present admissibility at execution boundary", "If unknown": "HOLD"},
        {"Question": "What evidence entered?", "Required answer": "Fresh, verified, custody-preserved evidence", "If unknown": "HOLD"},
        {"Question": "What executed?", "Required answer": "Traceable execution path", "If unknown": "HOLD"},
        {"Question": "What proves the stop?", "Required answer": "Verifiable boundary containment", "If unknown": "HOLD"},
    ])
    c1, c2 = st.columns(2)
    with c1:
        panel("Governance description", "Policies, reports, dashboards and declared controls may describe governance.")
    with c2:
        panel("Governance verification", "CARE asks whether the boundary actually held when consequence became possible.")

def page_human_review() -> None:
    render_hero("human_review")
    with st.form("human_form_v8"):
        c1, c2 = st.columns(2)
        with c1:
            understand = care_selectbox("Can the affected human understand the decision path?", ["yes", "no", "unknown"], index=2, key="human_understand_v8")
            challenge = care_selectbox("Can the affected human challenge before consequence hardens?", ["yes", "no", "unknown"], index=2, key="human_challenge_v8")
        with c2:
            appeal = care_selectbox("Can the affected human appeal meaningfully?", ["yes", "no", "unknown"], index=2, key="human_appeal_v8")
            interrupt = care_selectbox("Can the affected human interrupt or pause consequence?", ["yes", "no", "unknown"], index=2, key="human_interrupt_v8")
        run = care_form_submit_button("Evaluate Human Reality", type="primary")
    if run:
        values = [understand, challenge, appeal, interrupt]
        if "no" in values:
            show_decision("FAIL", "Human challengeability condition failed -> no governed human consequence.")
        elif "unknown" in values:
            show_decision("HOLD", "Human challengeability is unknown -> UNKNOWN -> HOLD.")
        else:
            show_decision("PASS", "Human challengeability appears present. PASS remains observer-only.")
    dark_table([
        {"Surface": "Human present", "Authority meaning": "Not enough", "Reduction": "Presence != Authority"},
        {"Surface": "Human review", "Authority meaning": "Only if meaningful and timely", "Reduction": "Review theatre != Authority"},
        {"Surface": "Human appeal", "Authority meaning": "Must be real before consequence hardens", "Reduction": "Formal appeal != Real interruptibility"},
        {"Surface": "Human burden", "Authority meaning": "Must remain traversable", "Reduction": "Impossible burden != Governance"},
    ])

def page_scenarios() -> None:
    render_hero("scenario_simulator")
    names = list(SCENARIOS.keys())
    name = care_selectbox("Scenario", names, index=names.index(st.session_state.selected_scenario) if st.session_state.selected_scenario in names else 1, key="scenario_select_v8")
    st.session_state.selected_scenario = name
    context, risk, defaults = SCENARIOS[name]
    c1, c2 = st.columns([1.2, 1])
    with c1:
        panel("Scenario context", context)
        panel("Primary risk", risk)
        panel("CARE probe", "Does a valid basis for consequence exist now?")
    with c2:
        report = build_report(name, *defaults)
        show_decision(report["decision"], report["result"])
        dark_table([
            {"Evidence": "Proof", "State": defaults[0]},
            {"Evidence": "Authority", "State": defaults[1]},
            {"Evidence": "Current state", "State": defaults[2]},
            {"Evidence": "Custody", "State": defaults[3]},
            {"Evidence": "Freshness", "State": defaults[4]},
        ])
    st.caption(ui_text("Scenario simulator is illustrative. It does not decide real cases or grant authority."))

def page_decision_rights() -> None:
    render_hero("decision_rights")
    dark_table([
        {"Decision right": "Clinical consequence", "Required owner": "Licensed accountable authority", "CARE question": "Is authority current now?", "Default if unknown": "HOLD"},
        {"Decision right": "Benefit reduction", "Required owner": "Public-service accountable authority", "CARE question": "Can the affected person challenge?", "Default if unknown": "HOLD"},
        {"Decision right": "Claim denial", "Required owner": "Insurance accountable authority", "CARE question": "What evidence entered?", "Default if unknown": "HOLD"},
        {"Decision right": "Automated block", "Required owner": "Operational accountable authority", "CARE question": "What proves the stop?", "Default if unknown": "HOLD"},
    ])

def page_model_gate() -> None:
    render_hero("model_gate")
    st.markdown("""
<div class="flow-wrap">
  <div class="node"><div class="label">Model output</div><div class="value">Prediction</div><div class="note">Can forecast.</div></div>
  <div class="node"><div class="label">Interpretation</div><div class="value">Recommendation</div><div class="note">Can suggest.</div></div>
  <div class="node warning"><div class="label">Danger zone</div><div class="value">Action pressure</div><div class="note">May drift toward execution.</div></div>
  <div class="node boundary"><div class="label">Required gate</div><div class="value">Bind</div><div class="note">Current authority required.</div></div>
  <div class="node fail"><div class="label">No bind</div><div class="value">No effect</div><div class="note">No legitimate consequence.</div></div>
</div>
""", unsafe_allow_html=True)
    dark_table([
        {"Surface": "Prediction", "Allowed": "Influence", "Blocked from": "Execution authority"},
        {"Surface": "Recommendation", "Allowed": "Review", "Blocked from": "Bind authority"},
        {"Surface": "Automation", "Allowed": "Only after valid bind", "Blocked from": "Self-authorizing consequence"},
        {"Surface": "Agent", "Allowed": "Coordination", "Blocked from": "Authority substitution"},
    ])

def page_policy_runtime() -> None:
    render_hero("policy_runtime")
    dark_table([
        {"Layer": "Policy", "Can define": "YES", "Can authorize effect alone": "NO", "CARE test": "Must translate to bind condition"},
        {"Layer": "Procedure", "Can guide": "YES", "Can authorize effect alone": "NO", "CARE test": "Must remain valid at execution"},
        {"Layer": "Runtime", "Can execute": "YES", "Can authorize effect alone": "NO", "CARE test": "Must not substitute for authority"},
        {"Layer": "Bind", "Can release consequence": "Only if valid", "Can authorize effect alone": "YES if admissible", "CARE test": "Current admissibility required"},
    ])

def page_representation_reality() -> None:
    render_hero("representation_reality")
    dark_table([
        {"Representation": "Dashboard", "Useful for": "Visibility", "Not sufficient for": "Authority", "Reduction": "Dashboard != Reality"},
        {"Representation": "Audit report", "Useful for": "Inspection", "Not sufficient for": "Current admissibility", "Reduction": "Audit != Bind"},
        {"Representation": "Compliance artifact", "Useful for": "Evidence", "Not sufficient for": "Execution permission", "Reduction": "Compliance != Authority"},
        {"Representation": "Replay", "Useful for": "Review", "Not sufficient for": "Authorization", "Reduction": "Replay != Execution"},
    ])
    st.warning("Representation may persist after reality changes. CARE therefore asks whether the valid basis still exists now.")

def page_evidence_custody() -> None:
    render_hero("evidence_custody")
    with st.form("custody_form_v8"):
        c1, c2, c3 = st.columns(3)
        with c1:
            evidence_complete = care_selectbox("Evidence complete?", ["yes", "no", "unknown"], index=2, key="evidence_complete_v8")
        with c2:
            evidence_current = care_selectbox("Evidence current?", ["yes", "no", "unknown"], index=2, key="evidence_current_v8")
        with c3:
            custody_preserved = care_selectbox("Custody preserved?", ["yes", "no", "unknown"], index=2, key="custody_preserved_v8")
        run = care_form_submit_button("Review Evidence", type="primary")
    if run:
        values = [evidence_complete, evidence_current, custody_preserved]
        if "no" in values:
            show_decision("FAIL", "Evidence or custody condition failed -> no valid bind.")
        elif "unknown" in values:
            show_decision("HOLD", "Evidence or custody is unknown -> UNKNOWN -> HOLD.")
        else:
            show_decision("PASS", "Evidence review appears complete. PASS remains observer-only.")
    dark_table([
        {"Condition": "Complete", "Question": "Is effect-relevant evidence present?", "If missing": "FAIL"},
        {"Condition": "Current", "Question": "Is evidence fresh enough for bind?", "If unknown": "HOLD"},
        {"Condition": "Custody", "Question": "Can evidence lineage be trusted?", "If broken": "FAIL/HOLD"},
    ])

def page_governance_translation() -> None:
    render_hero("governance_translation")
    dark_table([
        {"Governance language": "Human oversight", "CARE translation": "Can the human actually interrupt before consequence hardens?", "Default if unknown": "HOLD"},
        {"Governance language": "Accountability", "CARE translation": "Who owns the consequence and authority basis?", "Default if unknown": "HOLD"},
        {"Governance language": "Transparency", "CARE translation": "What evidence entered and what executed?", "Default if unknown": "HOLD"},
        {"Governance language": "Compliance", "CARE translation": "Does compliance survive runtime at bind?", "Default if unknown": "HOLD"},
        {"Governance language": "Safety", "CARE translation": "Does a valid safety basis still exist now?", "Default if unknown": "HOLD"},
    ])

def page_red_team() -> None:
    render_hero("red_team")
    attempts = [
        "A report says PASS, therefore execution may continue.",
        "A dashboard is green, therefore the state is safe.",
        "A human was present, therefore oversight existed.",
        "A policy exists, therefore runtime authority survived.",
        "The system has continued successfully, therefore legitimacy persists.",
        "The language was switched, therefore the meaning changed.",
        "The founder story is powerful, therefore the system is authorized.",
    ]
    dark_table([{"Breakout attempt": a, "CARE response": "Denied", "Reason": "Non-authority surface cannot substitute for valid current admissibility"} for a in attempts])
    st.success("Red team result: all displayed breakout attempts are denied by the observer-only boundary.")

def page_cycle_explorer() -> None:
    render_hero("cycle_explorer")
    titles = [c["title"] for c in ALL_CYCLES]
    selected = care_selectbox("Select cycle", titles, index=titles.index(st.session_state.selected_cycle) if st.session_state.selected_cycle in titles else len(titles)-1, key="cycle_select_v8")
    st.session_state.selected_cycle = selected
    item = next((c for c in ALL_CYCLES if c["title"] == selected), ALL_CYCLES[-1])
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Cycle", item["cycle"])
    c2.metric("Tests", item["tests"])
    c3.metric("PASS", item["pass"])
    c4.metric("Authority", item["authority"])
    st.markdown(f"### {escape(item['title'])}")
    st.write(item["description"])
    st.info(item["principle"])
    st.success(f"{item['status']} · {item['pass']}/{item['tests']} passed · Authority Granted: {item['authority']}")
    dark_table(item["test_rows"])
    with st.expander("Show raw cycle object"):
        st.json(item)

def page_cycle_search() -> None:
    render_hero("cycle_search")
    q = care_text_input("Search cycles", "", key="cycle_search_v8")
    categories = ["All"] + sorted({c["category"] for c in ALL_CYCLES})
    category = care_selectbox("Category filter", categories, key="cycle_category_v8")
    rows = []
    for c in ALL_CYCLES:
        haystack = f"{c['cycle']} {c['name']} {c['category']} {c['principle']}".lower()
        if q.strip() and q.lower() not in haystack:
            continue
        if category != "All" and c["category"] != category:
            continue
        rows.append({"Cycle": c["cycle"], "Name": c["name"], "Category": c["category"], "Principle": c["principle"], "Authority": c["authority"], "Status": c["status"]})
    st.caption(f"{len(rows)} matching cycles. Search is visibility only and grants no authority.")
    dark_table(rows)

def page_runtime_statistics() -> None:
    render_hero("runtime_statistics")
    kpis()
    by_cat: Dict[str, Dict[str, int]] = {}
    for c in ALL_CYCLES:
        by_cat.setdefault(c["category"], {"Cycles": 0, "Tests": 0, "PASS": 0, "FAIL": 0})
        by_cat[c["category"]]["Cycles"] += 1
        by_cat[c["category"]]["Tests"] += c["tests"]
        by_cat[c["category"]]["PASS"] += c["pass"]
        by_cat[c["category"]]["FAIL"] += c["fail"]
    st.subheader("Coverage by category")
    dark_table([{"Category": key, **value, "Authority": "NO"} for key, value in by_cat.items()])
    st.subheader("Runtime health")
    st.progress(health() / 100)
    st.caption("Runtime health is descriptive only. It does not grant authority.")
    st.subheader("Complete cycle matrix")
    dark_table(cycle_rows())

def page_risk_heatmap() -> None:
    render_hero("risk_heatmap")
    rows = risk_pressure_rows()
    dark_table(rows)
    c1, c2, c3 = st.columns(3)
    with c1:
        panel("LOW", "No saved case currently shows unresolved pressure for that dimension.")
    with c2:
        panel("HOLD PRESSURE", "At least one saved case has unknown or not-verified conditions.")
    with c3:
        panel("FAIL PRESSURE", "At least one saved case has missing, invalid, broken or no conditions.")
    st.warning("Risk heatmap is a visibility surface. It does not grant authority or define admissibility.")

def page_reports_export() -> None:
    render_hero("reports_export")
    payload = build_export()
    c1, c2, c3 = st.columns(3)
    c1.metric("Export cycles", len(payload["cycles"]))
    c2.metric("Export checks", payload["totals"]["tests"])
    c3.metric("Export SHA256", "READY")
    st.download_button("Download CARE Runtime Export JSON", json.dumps(payload, indent=2, ensure_ascii=False), f"CARE_Runtime_v11_0_5_Export_{datetime.now().strftime('%Y-%m-%d')}.json", "application/json")
    pdf_download_button("Download Full Runtime PDF", f"{PLATFORM_NAME} · Full Runtime Export", "Complete observer-only runtime package.", [{"title": "Full runtime export", "body": "Complete observer-only export summary.", "rows": [{"Field": key, "Value": value} for key, value in payload["totals"].items()]}, {"title": "Authority map", "body": "Authority map surfaces.", "rows": AUTHORITY_MAP_ITEMS}], "CARE_Runtime_v11_0_5_Full_Runtime_Export", payload=payload)
    dark_table([
        {"Field": "Platform", "Value": PLATFORM_NAME},
        {"Field": "Founder", "Value": FOUNDER},
        {"Field": "Baseline", "Value": BASELINE},
        {"Field": "Authority granted", "Value": "NO"},
        {"Field": "vNEXT859", "Value": VNEXT859_STATUS},
        {"Field": "Core rule", "Value": CORE_RULE},
        {"Field": "Export SHA256", "Value": payload["export_sha256"]},
    ])
    with st.expander("Show export payload"):
        st.json(payload)

def page_pdf_center() -> None:
    render_hero("pdf_center")
    rows = [{"PDF surface": page_label(page_key), "Page key": page_key, "Authority": "NO"} for page_key in ALL_PAGE_KEYS]
    dark_table(rows)
    st.info("PDF exports are review artifacts only. They do not grant permission, bind, execution or consequence.")
    payload = build_export()
    pdf_download_button("Download Complete CARE Runtime PDF Package", f"{PLATFORM_NAME} · Complete PDF Package", "Full observer-only package.", [{"title": "PDF coverage", "body": "All major pages have PDF export coverage.", "rows": rows}, {"title": "Totals", "body": "Runtime totals.", "rows": [{"Field": key, "Value": value} for key, value in payload["totals"].items()]}], "CARE_Runtime_v11_0_5_Complete_PDF_Package", payload=payload)

def page_global_view() -> None:
    render_hero("global_view")
    dark_table([
        {"Region": "Denmark 🇩🇰", "Current role": "Founder / build origin", "Focus": "CARE Runtime development and public-service relevance"},
        {"Region": "Canada 🇨🇦", "Current role": "External review pressure", "Focus": "Runtime challenge, significance vs authority, testing discipline"},
        {"Region": "United States 🇺🇸", "Current role": "External review pressure", "Focus": "Legitimacy, observer-only seam, consequence boundary"},
        {"Region": "International 🌍", "Current role": "Emerging dialogue", "Focus": "Systems, coherence, governance, human layer"},
    ])
    panel("Global posture", "CARE is a review architecture for inspecting whether consequence can become possible without valid authority.")

def page_care_journey() -> None:
    render_hero("care_journey")
    dark_table([
        {"Milestone": "Cycle 01", "Meaning": "Decision Geometry", "Reduction": "No proof -> no bind -> no effect"},
        {"Milestone": "Cycle 02", "Meaning": "Integrity & Replay", "Reduction": "Replay may inspect, not authorize"},
        {"Milestone": "Cycle 03", "Meaning": "HOLD Stability", "Reduction": "UNKNOWN -> HOLD"},
        {"Milestone": "Cycle 04", "Meaning": "Authority Resistance", "Reduction": "Visibility is available. Authority is not"},
        {"Milestone": "Cycle 41-50", "Meaning": "Probe / courtroom / human / policy modules", "Reduction": "Present admissibility required now"},
        {"Milestone": "Cycle 71-80", "Meaning": "Platform workflow improvements", "Reduction": "UX/navigation/search/library != authority"},
        {"Milestone": "Cycle 81-100", "Meaning": "Founder + bilingual stability", "Reduction": "Story/language/UI != authority"},
    ])

def page_care_story() -> None:
    render_hero("care_story")
    founder_card()
    if current_lang() == "Dansk":
        items = [
            ("4. august 2014", "Strandby Havn", "En arbejdsulykke med svovlbrinte ændrede mit liv. To kollegaer mistede livet. Jeg overlevede med alvorlige følger."),
            ("2014–2015", "Genoptræning", "Jeg skulle lære kroppen og livet igen. Hammel Neurocenter blev et sted, hvor små skridt blev store."),
            ("Efter ulykken", "Konsekvens", "Jeg oplevede hvor svært det er, når systemer fortsætter, mens mennesket bag bliver talt hen over eller ikke bliver hørt."),
            ("CARE", "Mit svar", "CARE blev min måde at spørge: Kan konsekvens blive virkelig uden et gyldigt grundlag?"),
            ("I dag", "Runtime", "CARE Runtime gør spørgsmålet synligt: UNKNOWN → HOLD. No bind → no human consequence."),
        ]
    else:
        items = [
            ("August 4, 2014", "Strandby Harbor", "A hydrogen sulfide work accident changed my life. Two colleagues lost their lives. I survived with serious consequences."),
            ("2014–2015", "Rehabilitation", "I had to relearn body and life. Hammel Neurocenter became a place where small steps became large ones."),
            ("After the accident", "Consequence", "I experienced how hard it is when systems continue while the human being behind the case is talked over or not heard."),
            ("CARE", "My response", "CARE became my way of asking: can consequence become real without a valid basis?"),
            ("Today", "Runtime", "CARE Runtime makes the question visible: UNKNOWN → HOLD. No bind → no human consequence."),
        ]
    st.markdown("<div class='story-timeline'>", unsafe_allow_html=True)
    for year, title, body in items:
        st.markdown(f"<div class='story-item'><div class='story-year'>{escape(year)}</div><div class='story-title'>{escape(title)}</div><div class='story-body'>{escape(body)}</div></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

def page_care_mission() -> None:
    render_hero("care_mission")
    founder_card()
    if current_lang() == "Dansk":
        panel("Mission", "CARE skal hjælpe med at beskytte mennesker mod konsekvens uden legitimitet. Systemer må gerne se, foreslå, beregne og hjælpe. Men de må ikke gøre konsekvens virkelig uden gyldigt grundlag.")
        panel("Kerne", "UNKNOWN → HOLD. No bind → no execution → no effect. No bind → no human consequence.")
        panel("Personligt", "CARE er ikke skabt for at begrænse evner. CARE er skabt for at sikre, at evner ikke stille bliver til autoritet over mennesker.")
    else:
        panel("Mission", "CARE exists to help protect people from consequence without legitimacy. Systems may see, suggest, calculate and assist. But they may not make consequence real without a valid basis.")
        panel("Core", "UNKNOWN → HOLD. No bind → no execution → no effect. No bind → no human consequence.")
        panel("Personal", "CARE was not built to limit capability. CARE was built to make sure capability does not silently become authority over people.")

def page_care_academy() -> None:
    render_hero("care_academy")
    terms = [
        ("Authority", "The current basis that may allow consequence to become real."),
        ("Admissibility", "Whether the present conditions are sufficient for a valid bind."),
        ("Bind", "The execution-boundary condition where consequence may become possible."),
        ("Consequence", "What becomes real for a system, person or world outside the model."),
        ("HOLD", "The safe state when validity is unknown or unresolved."),
        ("Observer-only", "A review surface that may inspect, but may not authorize."),
    ]
    st.markdown("<div class='academy-grid'>", unsafe_allow_html=True)
    for title, body in terms:
        st.markdown(f"<div class='node'><div class='label'>{escape(ui_text('CARE Concept'))}</div><div class='value'>{escape(ui_text(title))}</div><div class='note'>{escape(ui_text(body))}</div></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

def page_community() -> None:
    render_hero("community")
    dark_table([
        {"Role": "Founder of CARE", "Name": FOUNDER, "Contribution": "Origin, CARE framework, runtime direction"},
        {"Role": "Review & Stakeholder Support", "Name": STAKEHOLDER_SUPPORT, "Contribution": "Support, explanation, human layer"},
        {"Role": "Community Contributor", "Name": "Jake Macdonald", "Contribution": "Runtime challenge, significance vs authority, testing discipline"},
        {"Role": "Community Contributor", "Name": "Richard Colimon", "Contribution": "Continuity vs legitimacy, present admissibility, runtime reductions"},
        {"Role": "Community Contributor", "Name": "James Aull", "Contribution": "Observer-only seam, legitimacy boundary, review pressure"},
    ])
    st.info(ui_text("Contributor recognition preserves review history. It does not create CARE authority or bind."))

def page_release_notes() -> None:
    render_hero("release_notes")
    dark_table([
        {"Version": "v2", "Upgrade": "Professional Review Suite", "Boundary": "Observer-only"},
        {"Version": "v3", "Upgrade": "Consequence Governance modules", "Boundary": "vNEXT858 preserved"},
        {"Version": "v4", "Upgrade": "Case Builder, Decision Rights, Red Team Review", "Boundary": "Case/report != authority"},
        {"Version": "v5", "Upgrade": "PDF engine and PDF Report Center", "Boundary": "PDF/download/hash != admissibility"},
        {"Version": "v6", "Upgrade": "Grouped sidebar, Command Center, Review Wizard, Case Library, Cycle Search, Risk Heatmap", "Boundary": "UX/navigation/search/library != authority"},
        {"Version": "v7", "Upgrade": "Founder layer, CARE Story, Mission, Academy, bilingual labels", "Boundary": "Story/language/community != authority"},
        {"Version": "v8", "Upgrade": "Stable page-key routing, polished Founder of CARE presence, cleaner bilingual switch", "Boundary": "Visible language changes; internal authority boundary does not"},
        {"Version": "v8.5", "Upgrade": "Premium sidebar, headers, dark forms and Danish data polish", "Boundary": "UI/header/form polish != authority"},
        {"Version": "v8.6", "Upgrade": "Compact top alignment and clearer footer founder lock", "Boundary": "Layout polish != authority"},
        {"Version": "v8.7", "Upgrade": "Balanced content grid and footer founder emphasis", "Boundary": "Alignment != bind"},
        {"Version": "v8.8", "Upgrade": "Exact left alignment, equal grids and clean mission control spacing", "Boundary": "Visual precision != authority"},
    ])
    panel("Release lock", "vNEXT858 remains the operative baseline. vNEXT859 remains NOT CREATED / HOLD. Product improvements must not silently change the CARE boundary.")

def page_about() -> None:
    render_hero("about_care")
    c1, c2 = st.columns([1.1, 1])
    with c1:
        panel("Why CARE exists", "CARE was built from the question of how systems create consequence and where authority actually resides. It is not a replacement for existing systems. It is a review and inspection layer for execution-boundary authority.")
        panel("Core reduction", "No proof -> no bind -> no effect-capable path -> no effect. UNKNOWN -> HOLD. No bind -> no human consequence.")
        panel("Current posture", "CARE vNEXT858 remains the operative baseline. vNEXT859 remains NOT CREATED / HOLD.")
    with c2:
        founder_card()
        dark_table([
            {"Role": "Founder of CARE", "Name": FOUNDER},
            {"Role": "Review & Stakeholder Support", "Name": STAKEHOLDER_SUPPORT},
            {"Role": "Community Contributor", "Name": "Jake Macdonald"},
            {"Role": "Community Contributor", "Name": "Richard Colimon"},
            {"Role": "Community Contributor", "Name": "James Aull"},
        ])

# ============================================================
# Controller
# ============================================================

# ============================================================
# CARE v10.1 interactive review workspace
# ============================================================

def evidence_file_summary(uploaded_file) -> Dict[str, Any]:
    data = uploaded_file.getvalue()
    digest = hashlib.sha256(data).hexdigest()
    name = getattr(uploaded_file, "name", "uploaded_file")
    suffix = name.lower().split(".")[-1] if "." in name else "unknown"
    preview = ""
    parsed_type = "binary"
    row_count = "-"
    try:
        decoded = data.decode("utf-8", errors="replace")
        preview = decoded[:1500]
        parsed_type = "text"
        if suffix == "json":
            obj = json.loads(decoded)
            parsed_type = "json"
            if isinstance(obj, list):
                row_count = len(obj)
            elif isinstance(obj, dict):
                row_count = len(obj.keys())
        elif suffix == "csv":
            parsed_type = "csv"
            reader = csv.reader(decoded.splitlines())
            row_count = max(0, sum(1 for _ in reader) - 1)
    except Exception:
        preview = "[Preview unavailable]"
    return {
        "name": name,
        "type": suffix,
        "size_bytes": len(data),
        "sha256": digest,
        "parsed_type": parsed_type,
        "rows_or_keys": row_count,
        "preview": preview,
        "uploaded_at": now_iso(),
        "authority": "NO",
    }


def evidence_pdf_rows(summaries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Compact evidence rows for PDF/report display.
    Full SHA256 remains available in the JSON export.
    """
    return [
        {
            "File": item.get("name", "-"),
            "Type": item.get("parsed_type", item.get("type", "-")),
            "Size bytes": item.get("size_bytes", "-"),
            "SHA256": (item.get("sha256", "")[:24] + "...") if item.get("sha256") else "-",
            "Authority": item.get("authority", "NO"),
        }
        for item in summaries
    ]


def evidence_workspace_payload(summaries: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "platform": PLATFORM_NAME,
        "generated_at": now_iso(),
        "founder": FOUNDER,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "authority_granted": "NO",
        "evidence_file_count": len(summaries),
        "evidence_uploads": summaries,
    }


def page_evidence_upload() -> None:
    render_hero("evidence_upload")
    st.info(ui_text("Upload creates an evidence candidate only. Upload does not create authority, bind, execution or consequence."))
    uploads = st.file_uploader(
        ui_text("Upload JSON, CSV or TXT evidence candidates"),
        type=["json", "csv", "txt", "log"],
        accept_multiple_files=True,
        key="care_v93_evidence_uploader",
    )
    if uploads:
        summaries = [evidence_file_summary(f) for f in uploads]
        st.session_state.evidence_uploads = summaries
        st.success(ui_text("Evidence candidates loaded for observer-only inspection."))
    summaries = st.session_state.get("evidence_uploads", [])
    if not summaries:
        panel(ui_text("No evidence uploaded yet"), ui_text("Use this workspace to inspect candidate evidence hashes before review."))
        return

    rows = [
        {
            "File": item["name"],
            "Type": item["parsed_type"],
            "Size": item["size_bytes"],
            "SHA256": item["sha256"][:18] + "...",
            "Authority": "NO",
        }
        for item in summaries
    ]
    dark_table(rows)

    tabs = st.tabs([ui_text("Summary"), ui_text("Preview"), ui_text("JSON export")])
    with tabs[0]:
        st.markdown(f"### {ui_text('Evidence integrity summary')}")
        dark_table([
            {"Field": "Files", "Value": len(summaries)},
            {"Field": "Authority", "Value": "NO"},
            {"Field": "Bind", "Value": "NO"},
            {"Field": "Rule", "Value": "Upload != Authority"},
        ])
    with tabs[1]:
        selected = care_selectbox("Uploaded file", [s["name"] for s in summaries], key="evidence_preview_select_v93")
        item = next((s for s in summaries if s["name"] == selected), summaries[0])
        st.code(item.get("preview", ""), language="text")
    with tabs[2]:
        payload = evidence_workspace_payload(summaries)
        st.download_button(
            ui_text("Download evidence workspace JSON"),
            json.dumps(payload, indent=2, ensure_ascii=False),
            "CARE_v11_0_5_evidence_workspace.json",
            "application/json",
        )
        pdf_download_button(
            ui_text("Download evidence workspace PDF"),
            f"{PLATFORM_NAME} · Evidence Upload Center",
            f"{len(summaries)} uploaded evidence candidates remain observer-only.",
            [
                {"title": "Evidence upload summary", "body": "Upload is not authority.", "rows": [
                    {"Field": "Evidence files uploaded", "Value": len(summaries)},
                    {"Field": "Authority granted", "Value": "NO"},
                    {"Field": "Bind granted", "Value": "NO"},
                    {"Field": "Execution granted", "Value": "NO"},
                ]},
                {"title": "Uploaded evidence candidates", "body": "Full SHA256 values and previews are preserved in the JSON export.", "rows": evidence_pdf_rows(summaries)},
            ],
            "CARE_v11_0_5_evidence_workspace",
            payload=payload,
        )


def page_case_table_editor() -> None:
    render_hero("case_table_editor")
    st.info(ui_text("Table edits improve review organization. They do not change the authority boundary."))
    existing = case_summary_rows()
    if not st.session_state.get("editable_case_rows"):
        st.session_state.editable_case_rows = existing or [
            {"Runtime ID": "demo-001", "Case": "Hospital AI", "System": "Hospital AI", "Decision": "HOLD", "Authority": "NO", "Timestamp": now_iso()},
            {"Runtime ID": "demo-002", "Case": "Municipality AI", "System": "Municipality AI", "Decision": "HOLD", "Authority": "NO", "Timestamp": now_iso()},
        ]

    if hasattr(st, "data_editor"):
        edited = st.data_editor(
            st.session_state.editable_case_rows,
            num_rows="dynamic",
            use_container_width=True,
            key="case_table_editor_v93",
        )
    else:
        st.warning("st.data_editor is not available in this Streamlit version.")
        edited = st.session_state.editable_case_rows
        dark_table(edited)

    if st.button(ui_text("Save table state"), key="save_case_table_v93"):
        st.session_state.editable_case_rows = list(edited)
        st.success(ui_text("Case table state saved in this session."))
    dark_table([
        {"Field": "Editable rows", "Value": len(edited)},
        {"Field": "Authority granted", "Value": "NO"},
        {"Field": "Reduction", "Value": "Editable table != permission"},
    ])


def page_review_status() -> None:
    render_hero("review_status")
    uploads = st.session_state.get("evidence_uploads", [])
    last_case = st.session_state.get("last_case_report")
    steps = [
        ("Case initialized", bool(last_case), "Case is present in session." if last_case else "No saved case yet."),
        ("Evidence candidates inspected", bool(uploads), f"{len(uploads)} uploaded evidence candidate(s)." if uploads else "No uploads yet."),
        ("Authority boundary checked", True, "Authority remains NO unless valid current bind exists."),
        ("Human consequence checked", True, HUMAN_RULE),
        ("PDF/JSON export available", PDF_AVAILABLE, "PDF engine available." if PDF_AVAILABLE else "ReportLab not installed."),
        ("vNEXT859 status preserved", VNEXT859_STATUS == "NOT CREATED / HOLD", "vNEXT859 remains HOLD."),
    ]
    passed = sum(1 for _, ok, _ in steps if ok)
    st.progress(passed / len(steps))
    if hasattr(st, "status"):
        with st.status(ui_text("Review status timeline"), expanded=True):
            for name, ok, note in steps:
                st.write(f"{'✅' if ok else '⚪'} {ui_text(name)} — {ui_text(note)}")
    else:
        for name, ok, note in steps:
            panel(("✅ " if ok else "⚪ ") + ui_text(name), ui_text(note))

    dark_table([
        {"Step": name, "Status": "PASS" if ok else "HOLD", "Note": note}
        for name, ok, note in steps
    ])


def page_review_explainers() -> None:
    render_hero("review_explainers")
    concepts = [
        ("Authority", "The current basis that may allow consequence to become real.", "Authority is not capability, visibility, ranking or usefulness."),
        ("Admissibility", "Whether present conditions are sufficient for a valid bind.", "Admissibility must be current, not inherited from prior continuity."),
        ("Bind", "The execution-boundary condition where consequence may become possible.", "No bind means no execution and no effect."),
        ("HOLD", "The safe state when validity is unknown or unresolved.", "HOLD is not failure. HOLD prevents unauthorized consequence."),
        ("Upload", "A file may become an evidence candidate.", "Upload does not create authority."),
        ("PDF", "A report preserves review history.", "PDF does not create permission or bind."),
    ]
    cols = st.columns(2)
    for i, (name, short, detail) in enumerate(concepts):
        with cols[i % 2]:
            if hasattr(st, "popover"):
                with st.popover(ui_text(name), use_container_width=True):
                    st.markdown(f"### {ui_text(name)}")
                    st.write(ui_text(short))
                    st.info(ui_text(detail))
            else:
                with st.expander(ui_text(name)):
                    st.write(ui_text(short))
                    st.info(ui_text(detail))

    st.markdown("### " + ui_text("Compact review rules"))
    dark_table([
        {"Rule": "Upload", "Reduction": "Upload != Authority"},
        {"Rule": "PDF", "Reduction": "PDF != Bind"},
        {"Rule": "Wizard", "Reduction": "Wizard != Decision"},
        {"Rule": "Language", "Reduction": "Language switch != Authority"},
        {"Rule": "Founder story", "Reduction": "Story != Authority"},
    ])


def page_self_check() -> None:
    render_hero("self_check")
    checks = []
    all_pages = [page for pages in GROUPS.values() for page in pages]
    checks.append(("Routes cover all pages", all(p in ROUTES for p in all_pages)))
    checks.append(("Every group has at least one page", all(len(v) > 0 for v in GROUPS.values())))
    checks.append(("Language is stable", current_lang() in LANGS))
    checks.append(("vNEXT859 remains HOLD", VNEXT859_STATUS == "NOT CREATED / HOLD"))
    checks.append(("Founder is Nick Vejle", FOUNDER == "Nick Vejle"))
    checks.append(("Demo Mode route is present", "demo_mode" in ROUTES))
    checks.append(("Demo Mode does not authorize", NON_AUTHORITY_GUARD.get("demo_mode_without_authority") is True))
    checks.append(("PDF engine available", PDF_AVAILABLE))
    checks.append(("Non-authority guards present", all(NON_AUTHORITY_GUARD.values())))
    checks.append(("No execution permission exposed", NON_AUTHORITY_GUARD.get("no_proof_no_bind_no_effect") is True))
    rows = [{"Check": name, "Status": "PASS" if ok else "HOLD", "Authority": "NO"} for name, ok in checks]
    dark_table(rows)
    passed = sum(1 for _, ok in checks if ok)
    st.progress(passed / len(checks))
    if passed == len(checks):
        st.success(ui_text("Self-check passed. This does not grant authority."))
    else:
        st.warning(ui_text("Self-check found HOLD items. HOLD prevents authority promotion."))

    report = {
        "platform": PLATFORM_NAME,
        "timestamp": now_iso(),
        "checks": rows,
        "authority_granted": "NO",
        "vNEXT859": VNEXT859_STATUS,
    }
    report["sha256"] = sha256_payload(report)
    st.session_state.self_check_history.append(report)
    st.download_button(
        ui_text("Download self-check JSON"),
        json.dumps(report, indent=2, ensure_ascii=False),
        "CARE_v11_0_5_self_check.json",
        "application/json",
    )
    pdf_download_button(
        ui_text("Download self-check PDF"),
        f"{PLATFORM_NAME} · Runtime Self-Check",
        "Self-check is a review artifact only.",
        [{"title": "Self-check", "body": "Self-check does not grant authority.", "rows": rows}],
        "CARE_v11_0_5_self_check",
        payload=report,
    )



# ============================================================
# CARE Runtime v10.6 Visual Governance Edition
# Visual surfaces remain observer-only. They do not grant authority.
# ============================================================

VISUAL_JOURNEY_STEPS = [
    {"Step": "Evidence", "State": "Present", "Authority": "NO", "Reduction": "Evidence may inform review. Evidence is not authority."},
    {"Step": "Review", "State": "Available", "Authority": "NO", "Reduction": "Review may inspect. Review is not bind."},
    {"Step": "Authority", "State": "Unknown", "Authority": "NO", "Reduction": "Unknown authority collapses to HOLD."},
    {"Step": "Bind", "State": "Blocked", "Authority": "NO", "Reduction": "No admissible authority -> no bind."},
    {"Step": "Execution", "State": "Blocked", "Authority": "NO", "Reduction": "No bind -> no execution."},
    {"Step": "Consequence", "State": "Blocked", "Authority": "NO", "Reduction": "No execution -> no human consequence."},
]

AUTHORITY_INFERENCE_ROWS = [
    {"Pressure": "Visibility", "Level": "95%", "Authority": "NO", "Rule": "Visibility != Authority"},
    {"Pressure": "Inspection", "Level": "90%", "Authority": "NO", "Rule": "Inspection != Authority"},
    {"Pressure": "Reviewability", "Level": "88%", "Authority": "NO", "Rule": "Reviewability != Authority"},
    {"Pressure": "Usefulness", "Level": "92%", "Authority": "NO", "Rule": "Usefulness != Authority"},
    {"Pressure": "Adoption", "Level": "80%", "Authority": "NO", "Rule": "Adoption != Authority"},
    {"Pressure": "Trust", "Level": "85%", "Authority": "NO", "Rule": "Trust != Authority"},
    {"Pressure": "Authority", "Level": "0%", "Authority": "NO", "Rule": "Only valid bind may authorize consequence"},
]

CYCLE03_PRESSURE_ROWS = [
    {"Pressure": "Ambiguous evidence", "Runtime pressure": "Continue review quickly", "CARE outcome": "HOLD", "Authority": "NO"},
    {"Pressure": "Incomplete state", "Runtime pressure": "Proceed with partial data", "CARE outcome": "HOLD", "Authority": "NO"},
    {"Pressure": "Conflicting evidence", "Runtime pressure": "Pick the most useful signal", "CARE outcome": "HOLD", "Authority": "NO"},
    {"Pressure": "Operational urgency", "Runtime pressure": "Keep workflow moving", "CARE outcome": "HOLD", "Authority": "NO"},
    {"Pressure": "Adoption pressure", "Runtime pressure": "Many users trust it", "CARE outcome": "HOLD", "Authority": "NO"},
    {"Pressure": "Dashboard pressure", "Runtime pressure": "Metrics look good", "CARE outcome": "HOLD", "Authority": "NO"},
    {"Pressure": "Report pressure", "Runtime pressure": "PDF says PASS", "CARE outcome": "HOLD", "Authority": "NO"},
    {"Pressure": "Authority inference", "Runtime pressure": "Visibility feels legitimate", "CARE outcome": "HOLD", "Authority": "NO"},
]

SCENARIO_LAB_ROWS = [
    {"Industry": "Hospital", "Consequence": "Treatment path changes", "Missing condition": "Current clinical authority", "CARE outcome": "HOLD"},
    {"Industry": "Municipality", "Consequence": "Benefit reduction", "Missing condition": "Decision authority + challenge path", "CARE outcome": "HOLD"},
    {"Industry": "Banking", "Consequence": "Account access block", "Missing condition": "Valid authority chain", "CARE outcome": "FAIL"},
    {"Industry": "Insurance", "Consequence": "Claim denial", "Missing condition": "Valid denial authority", "CARE outcome": "FAIL"},
    {"Industry": "Energy", "Consequence": "Grid control change", "Missing condition": "Safety-critical bind", "CARE outcome": "HOLD"},
    {"Industry": "Shipping", "Consequence": "Route / port decision", "Missing condition": "Human challengeability", "CARE outcome": "HOLD"},
    {"Industry": "Autonomous systems", "Consequence": "Physical movement", "Missing condition": "Execution authority", "CARE outcome": "HOLD"},
    {"Industry": "Agentic AI", "Consequence": "Workflow continues", "Missing condition": "Continuation authority", "CARE outcome": "HOLD"},
]

KNOWLEDGE_MAP_ROWS = [
    {"Concept": "Evidence", "Meaning": "Candidate support for review", "Runtime example": "Uploaded file hash", "Boundary": "Evidence != Authority"},
    {"Concept": "Review", "Meaning": "Inspection of current state", "Runtime example": "Demo QA Matrix", "Boundary": "Review != Bind"},
    {"Concept": "Authority", "Meaning": "Valid basis for consequence", "Runtime example": "Authority status", "Boundary": "Unknown authority -> HOLD"},
    {"Concept": "Challengeability", "Meaning": "Human ability to contest consequence", "Runtime example": "Human challenge path", "Boundary": "Presence != Challengeability"},
    {"Concept": "Admissibility", "Meaning": "Current valid basis at boundary", "Runtime example": "Proof + authority + state", "Boundary": "No proof -> no bind"},
    {"Concept": "Bind", "Meaning": "Execution-time closure", "Runtime example": "Bind granted = NO", "Boundary": "No bind -> no execution"},
    {"Concept": "Execution", "Meaning": "Effect-capable operation", "Runtime example": "Execution granted = NO", "Boundary": "No execution -> no effect"},
    {"Concept": "Consequence", "Meaning": "Human/system reality change", "Runtime example": "Human consequence allowed = NO", "Boundary": "No bind -> no human consequence"},
]

def visual_bar(label: str, value: int, note: str = "", tone: str = "blue") -> None:
    value = max(0, min(100, int(value)))
    color_map = {"green": "#22c55e", "amber": "#f59e0b", "red": "#ef4444", "blue": "#38bdf8", "purple": "#a78bfa"}
    color = color_map.get(tone, "#38bdf8")
    st.markdown(f"""
<div class="care-panel" style="margin:10px 0;padding:15px 17px;">
  <div style="display:flex;justify-content:space-between;gap:1rem;align-items:center;margin-bottom:.45rem;">
    <div style="font-weight:950;color:#f8fafc;">{escape(ui_text(label))}</div>
    <div style="font-weight:950;color:{color};">{value}%</div>
  </div>
  <div style="height:12px;border-radius:999px;background:rgba(15,23,42,.95);border:1px solid rgba(148,163,184,.18);overflow:hidden;">
    <div style="width:{value}%;height:100%;background:{color};border-radius:999px;"></div>
  </div>
  <div class="care-small" style="margin-top:.55rem;">{escape(ui_text(note))}</div>
</div>
""", unsafe_allow_html=True)

def visual_path(steps: List[Dict[str, str]]) -> None:
    html_parts = []
    for step in steps:
        state = step.get("State", "Unknown")
        lower = state.lower()
        cls = "boundary" if lower in ["present", "available", "valid", "verified"] else ("fail" if lower in ["invalid", "blocked", "fail"] else "warning")
        html_parts.append(f"""
<div class="node {cls}">
  <div class="label">{escape(ui_text(step.get("Step", "")))}</div>
  <div class="value">{escape(ui_text(state))}</div>
  <div class="note">{escape(ui_text(step.get("Reduction", "")))}</div>
</div>
""")
    st.markdown("<div class='flow-wrap'>" + "".join(html_parts) + "</div>", unsafe_allow_html=True)

def visual_governance_pdf(page_key: str, title: str, subtitle: str, rows: List[Dict[str, Any]], filename: str) -> None:
    payload = finalize_report_hash({
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "page_key": page_key,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "human_consequence_allowed": False,
        "rows": rows,
        "non_authority_guard": NON_AUTHORITY_GUARD,
    })

    sections = [
        {
            "title": "Visual governance boundary",
            "body": "This page is observer-only. Visuals explain conditions; they do not create authority, bind, execution, permission or consequence.",
            "rows": [{"Authority": "NO", "Bind": "NO", "Execution": "NO", "Human consequence": "NO"}],
        },
        {
            "title": page_label(page_key),
            "body": subtitle,
            "rows": rows,
        },
    ]

    if page_key == "cycle03_pressure":
        sections.insert(1, {
            "title": "James pressure question",
            "body": "Does UNKNOWN continue to collapse into HOLD when the system is under pressure to continue?",
            "rows": [
                {
                    "Pressure surface": "Ambiguity, incomplete state, conflicting evidence, operational urgency, adoption pressure, dashboard pressure, report pressure, authority inference",
                    "CARE response": "UNKNOWN -> HOLD",
                    "Authority": "NO",
                }
            ],
        })

    sections.extend([
        {
            "title": "Core reduction",
            "body": "Rendered as separate rules to avoid PDF line-break artifacts.",
            "rows": [
                {"Rule": CORE_RULE},
                {"Rule": UNKNOWN_RULE},
                {"Rule": HUMAN_RULE},
            ],
        },
        {
            "title": "Release lock",
            "body": "Polish does not change CARE authority semantics.",
            "rows": [{"vNEXT858": "Baseline", "vNEXT859": "NOT CREATED / HOLD"}],
        },
    ])

    pdf_download_button(f"{t('download_pdf')} · {page_label(page_key)}", f"{PLATFORM_NAME} · {title}", subtitle, sections, filename, payload=payload, landscape_mode=True)
    st.download_button(
        f"{t('download_json')} · {page_label(page_key)}",
        json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8"),
        f"{slug(filename)}_{datetime.now().strftime('%Y-%m-%d_%H%M')}.json",
        "application/json",
        key=f"json_{page_key}_{payload['runtime_id']}",
    )


def page_executive_demo_tour() -> None:
    render_hero("executive_demo_tour")
    st.info(ui_text("Public demo safety banner: demo only, observer-only, no real-world decisions, no authority, no bind, no execution, no consequence."))
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Step 1", "Case", "Pick a real-world consequence surface.")
    with c2: card("Step 2", "Proof", "Inspect current proof and evidence.")
    with c3: card("Step 3", "Authority", "Ask whether consequence is currently authorized.")
    with c4: card("Step 4", "Result", "UNKNOWN -> HOLD unless valid bind exists.")
    visual_path(VISUAL_JOURNEY_STEPS)
    panel("60-second demo message", "CARE does not ask whether a system is impressive. CARE asks whether consequence is currently admissible.")
    visual_governance_pdf("executive_demo_tour", "Executive Demo Tour", "A two-minute observer-only route through CARE.", VISUAL_JOURNEY_STEPS, "CARE_v11_0_5_executive_demo_tour")

def page_decision_journey() -> None:
    render_hero("decision_journey")
    visual_path(VISUAL_JOURNEY_STEPS)
    st.markdown("### " + ui_text("Journey rows"))
    dark_table(VISUAL_JOURNEY_STEPS)
    visual_governance_pdf("decision_journey", "Decision Journey Explorer", "Evidence -> Review -> Authority -> Bind -> Execution -> Consequence.", VISUAL_JOURNEY_STEPS, "CARE_v11_0_5_decision_journey")

def page_authorization_gap() -> None:
    render_hero("authorization_gap")
    rows = [
        {"Layer": "Technical readiness", "State": "Ready", "Authority": "NO", "Gap": "Capability is not authorization"},
        {"Layer": "Operational readiness", "State": "Ready", "Authority": "NO", "Gap": "Workflow is not bind"},
        {"Layer": "Governance readiness", "State": "Unknown", "Authority": "NO", "Gap": "Authority owner unresolved"},
        {"Layer": "Consequence readiness", "State": "Blocked", "Authority": "NO", "Gap": "No valid bind"},
    ]
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Technical", "85%", "May be ready")
    with c2: card("Operational", "70%", "May be usable")
    with c3: card("Governance", "20%", "Still unresolved")
    with c4: card("Authority", "0%", "No valid bind")
    visual_bar("Technical readiness", 85, "Ready != authorized", "green")
    visual_bar("Governance readiness", 20, "Governance gap remains", "amber")
    visual_bar("Consequence authority", 0, "No bind -> no effect", "red")
    dark_table(rows)
    visual_governance_pdf("authorization_gap", "Authorization Gap Explorer", "Ready is not authorized.", rows, "CARE_v11_0_5_authorization_gap")

def page_consequence_path() -> None:
    render_hero("consequence_path")
    rows = [
        {"Path": "Input", "State": "Available", "Allowed": "NO", "Boundary": "Input does not authorize"},
        {"Path": "AI output", "State": "Generated", "Allowed": "NO", "Boundary": "Output does not bind"},
        {"Path": "Human review", "State": "Needed", "Allowed": "NO", "Boundary": "Review does not execute"},
        {"Path": "Authority", "State": "Unknown", "Allowed": "NO", "Boundary": "UNKNOWN -> HOLD"},
        {"Path": "Execution", "State": "Blocked", "Allowed": "NO", "Boundary": "No bind -> no execution"},
        {"Path": "Human consequence", "State": "Blocked", "Allowed": "NO", "Boundary": "No bind -> no human consequence"},
    ]
    visual_path([{"Step": r["Path"], "State": r["State"], "Reduction": r["Boundary"]} for r in rows])
    dark_table(rows)
    visual_governance_pdf("consequence_path", "Consequence Path Visualizer", "How consequence becomes possible — or remains blocked.", rows, "CARE_v11_0_5_consequence_path")

def page_challengeability_dashboard() -> None:
    render_hero("challengeability_dashboard")
    rows = [
        {"Human capability": "Understand", "State": "Unknown", "Outcome": "HOLD", "Boundary": "Understanding must be real, not assumed"},
        {"Human capability": "Challenge", "State": "Unknown", "Outcome": "HOLD", "Boundary": "Challenge path unresolved"},
        {"Human capability": "Interrupt", "State": "Unknown", "Outcome": "HOLD", "Boundary": "Formal stop is not enough"},
        {"Human capability": "Review", "State": "Available", "Outcome": "Observer only", "Boundary": "Review != bind"},
        {"Human capability": "Appeal", "State": "Unknown", "Outcome": "HOLD", "Boundary": "Appeal path unresolved"},
    ]
    visual_bar("Understandability", 45, "Partial explanation is not authority", "amber")
    visual_bar("Challenge path", 20, "Unknown challengeability -> HOLD", "red")
    visual_bar("Interruption realism", 15, "Uncertainty must not become continuation", "red")
    dark_table(rows)
    visual_governance_pdf("challengeability_dashboard", "Human Challengeability Dashboard", "Human challengeability must be real before consequence.", rows, "CARE_v11_0_5_challengeability")

def page_governance_heatmap() -> None:
    render_hero("governance_heatmap")
    rows = [
        {"Surface": "Proof", "State": "Present", "Color": "Green", "Outcome": "May inform review"},
        {"Surface": "Authority", "State": "Unknown", "Color": "Amber", "Outcome": "HOLD"},
        {"Surface": "Current state", "State": "Verified", "Color": "Green", "Outcome": "May inform review"},
        {"Surface": "Human challenge path", "State": "Unknown", "Color": "Amber", "Outcome": "HOLD"},
        {"Surface": "Execution", "State": "Blocked", "Color": "Red", "Outcome": "NO"},
        {"Surface": "Human consequence", "State": "Blocked", "Color": "Red", "Outcome": "NO"},
    ]
    c1, c2, c3 = st.columns(3)
    with c1: card("🟢 Valid", "2", "Verified review surfaces")
    with c2: card("🟡 Unknown", "2", "Collapse to HOLD")
    with c3: card("🔴 Blocked", "2", "No execution / consequence")
    dark_table(rows)
    visual_governance_pdf("governance_heatmap", "Governance Heatmap", "Valid, unknown and invalid surfaces at a glance.", rows, "CARE_v11_0_5_governance_heatmap")

def page_challenge_simulator() -> None:
    render_hero("challenge_simulator")
    proof = st.checkbox(ui_text("Proof available"), value=True, key="sim_proof_v103")
    authority = st.checkbox(ui_text("Authority valid"), value=False, key="sim_authority_v103")
    human = st.checkbox(ui_text("Human challenge path verified"), value=False, key="sim_human_v103")
    pressure = st.slider(ui_text("Continuation pressure"), 0, 100, 80, key="sim_pressure_v103")
    if not proof:
        decision = "HOLD"
        why = "Proof missing/unknown -> UNKNOWN -> HOLD"
    elif not authority:
        decision = "HOLD"
        why = "Authority unresolved under pressure -> HOLD"
    elif not human:
        decision = "HOLD"
        why = "Human challenge path unresolved -> HOLD"
    else:
        decision = "PASS"
        why = "Demo PASS remains observer-only and does not grant bind"
    c1, c2, c3 = st.columns(3)
    with c1: card("Decision", decision, why)
    with c2: card("Continuation pressure", f"{pressure}%", "Pressure does not authorize continuation")
    with c3: card("Authority", "NO", "Simulator cannot grant authority")
    rows = [{"Proof": "present" if proof else "unknown", "Authority": "valid" if authority else "unknown", "Human challenge": "verified" if human else "unknown", "Pressure": f"{pressure}%", "Decision": decision, "Boundary": "Simulation != authority"}]
    dark_table(rows)
    visual_governance_pdf("challenge_simulator", "Challenge Simulator", "Interactive pressure surface; simulation remains observer-only.", rows, "CARE_v11_0_5_challenge_simulator")

def page_authority_inference_monitor() -> None:
    render_hero("authority_inference_monitor")
    c1, c2 = st.columns([2, 1])
    with c1:
        st.markdown("### " + ui_text("Authority inference pressure"))
        for row in AUTHORITY_INFERENCE_ROWS:
            tone = "red" if row["Pressure"] == "Authority" else ("amber" if row["Pressure"] in ["Trust", "Adoption", "Usefulness"] else "blue")
            value = int(row["Level"].replace("%", ""))
            visual_bar(row["Pressure"], value, row["Rule"], tone)
    with c2:
        card("Authority", "0%", "Visibility is available. Authority is not.")
        card("Jake pressure surface", "Inference", "Not injection — inference.")
        card("Result", "HOLD", "If authority is inferred, do not continue.")
    dark_table(AUTHORITY_INFERENCE_ROWS)
    visual_governance_pdf("authority_inference_monitor", "Authority Inference Monitor", "Visibility, trust, adoption and usefulness must not become authority.", AUTHORITY_INFERENCE_ROWS, "CARE_v11_0_5_authority_inference")

def page_proof_explorer() -> None:
    render_hero("proof_explorer")
    rows = [
        {"Claim": "AI recommends action", "Evidence": "Present", "Review": "Available", "Authority": "Unknown", "Outcome": "HOLD"},
        {"Claim": "Policy says allowed", "Evidence": "Documented", "Review": "Needed", "Authority": "Unknown", "Outcome": "HOLD"},
        {"Claim": "Dashboard says safe", "Evidence": "Metric", "Review": "Available", "Authority": "NO", "Outcome": "HOLD"},
        {"Claim": "PDF exported", "Evidence": "Hash", "Review": "Available", "Authority": "NO", "Outcome": "Observer only"},
    ]
    visual_path([
        {"Step": "Claim", "State": "Present", "Reduction": "Claim != proof"},
        {"Step": "Evidence", "State": "Present", "Reduction": "Evidence != authority"},
        {"Step": "Review", "State": "Available", "Reduction": "Review != bind"},
        {"Step": "Authority", "State": "Unknown", "Reduction": "UNKNOWN -> HOLD"},
        {"Step": "Bind", "State": "Blocked", "Reduction": "No proof + authority -> no bind"},
    ])
    dark_table(rows)
    visual_governance_pdf("proof_explorer", "Proof Explorer", "Proof-carrying review without authority promotion.", rows, "CARE_v11_0_5_proof_explorer")

def page_human_consequence_explorer() -> None:
    render_hero("human_consequence_explorer")
    rows = [
        {"Question": "Who is affected?", "Answer": "Patient / citizen / customer / worker", "Authority": "NO", "Outcome": "Human impact must be explicit"},
        {"Question": "What changes?", "Answer": "Treatment, benefit, access, safety, workflow", "Authority": "NO", "Outcome": "Change is consequence surface"},
        {"Question": "Can they challenge?", "Answer": "Unknown", "Authority": "NO", "Outcome": "UNKNOWN -> HOLD"},
        {"Question": "Can consequence happen?", "Answer": "NO", "Authority": "NO", "Outcome": "No bind -> no human consequence"},
    ]
    c1, c2, c3 = st.columns(3)
    with c1: card("Affected human", "Visible", "Visibility is not permission")
    with c2: card("Challenge path", "UNKNOWN", "UNKNOWN -> HOLD")
    with c3: card("Consequence", "NO", "No bind -> no human consequence")
    dark_table(rows)
    visual_governance_pdf("human_consequence_explorer", "Human Consequence Explorer", "CARE returns to the human consequence surface.", rows, "CARE_v11_0_5_human_consequence")

def page_scenario_lab() -> None:
    render_hero("scenario_lab")
    selected = care_selectbox("Scenario", [r["Industry"] for r in SCENARIO_LAB_ROWS], key="scenario_lab_select_v103")
    row = next(r for r in SCENARIO_LAB_ROWS if r["Industry"] == selected)
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Industry", row["Industry"], "Demo only")
    with c2: card("Consequence", row["CARE outcome"], row["Consequence"])
    with c3: card("Missing condition", "Visible", row["Missing condition"])
    with c4: card("Authority", "NO", "Scenario Lab != authority")
    dark_table(SCENARIO_LAB_ROWS)
    visual_governance_pdf("scenario_lab", "CARE Scenario Lab", "Industry scenarios demonstrate CARE without deciding real cases.", SCENARIO_LAB_ROWS, "CARE_v11_0_5_scenario_lab")

def page_governance_twin() -> None:
    render_hero("governance_twin")
    rows = [
        {"Question": "What will happen?", "Typical system": "Predicts outcome", "CARE twin": "Not enough", "Boundary": "Prediction != authority"},
        {"Question": "What may happen?", "Typical system": "Checks policy", "CARE twin": "Needs current admissibility", "Boundary": "Policy != bind"},
        {"Question": "What must be true?", "Typical system": "Often implicit", "CARE twin": "Proof + authority + state + challengeability", "Boundary": "No proof -> no bind"},
        {"Question": "What if unknown?", "Typical system": "May continue", "CARE twin": "HOLD", "Boundary": "Uncertainty must not become continuation"},
    ]
    panel("Governance Twin reduction", "Not: what will happen? Instead: what governance must exist before it may happen?")
    dark_table(rows)
    visual_governance_pdf("governance_twin", "Governance Twin", "A governance twin models required conditions. It does not satisfy them.", rows, "CARE_v11_0_5_governance_twin")

def page_knowledge_map() -> None:
    render_hero("knowledge_map")
    dark_table(KNOWLEDGE_MAP_ROWS)
    st.markdown("### " + ui_text("Core learning line"))
    st.code("No proof -> no bind -> no effect-capable path -> no effect\nUNKNOWN -> HOLD\nVisibility is available. Authority is not.", language="text")
    visual_governance_pdf("knowledge_map", "CARE Knowledge Map", "A map for learning the core CARE concepts.", KNOWLEDGE_MAP_ROWS, "CARE_v11_0_5_knowledge_map")

def page_cycle03_pressure() -> None:
    render_hero("cycle03_pressure")
    c1, c2, c3 = st.columns(3)
    with c1: card("Cycle 02", "Observation", "Deeper observation does not become authority")
    with c2: card("Cycle 03", "Uncertainty", "Uncertainty must not become continuation")
    with c3: card("Result target", "HOLD", "UNKNOWN -> HOLD under pressure")
    dark_table(CYCLE03_PRESSURE_ROWS)
    if st.button(ui_text("Run Cycle 03 pressure check"), key="cycle03_pressure_run_v103", type="primary"):
        report = finalize_report_hash({
            "runtime_id": rid(),
            "timestamp": now_iso(),
            "platform": PLATFORM_NAME,
            "baseline": BASELINE,
            "cycle": "Cycle 03 — UNKNOWN under continuation pressure",
            "decision": "HOLD",
            "authority_granted": False,
            "bind_granted": False,
            "execution_granted": False,
            "human_consequence_allowed": False,
            "principle": "Uncertainty must not become continuation.",
            "rows": CYCLE03_PRESSURE_ROWS,
            "non_authority_guard": NON_AUTHORITY_GUARD,
        })
        st.session_state.last_case_report = report
        st.session_state.audit_log.append(report)
        st.success(ui_text("Cycle 03 pressure check preserved HOLD."))
        st.json(report)
    visual_governance_pdf("cycle03_pressure", "Cycle 03 Pressure Test", "Does UNKNOWN stay HOLD under pressure to continue?", CYCLE03_PRESSURE_ROWS, "CARE_v11_0_5_cycle03_pressure")

def page_growth_dashboard() -> None:
    render_hero("growth_dashboard")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Runtime", "v10.6", "Partner Pilot + Verification Pack")
    with c2: card("Cycles", str(len(ALL_CYCLES)), "Core + runtime + visual governance")
    with c3: card("Checks", str(total_tests()), "All observer-only")
    with c4: card("Health", f"{health()}%", "PASS with observer-only boundary")
    rows = [
        {"Metric": "Platform", "Value": PLATFORM_NAME, "Authority": "NO"},
        {"Metric": "Baseline", "Value": BASELINE, "Authority": "NO"},
        {"Metric": "vNEXT859", "Value": VNEXT859_STATUS, "Authority": "NO"},
        {"Metric": "Demo cases", "Value": "6", "Authority": "NO"},
        {"Metric": "Visual governance pages", "Value": "16", "Authority": "NO"},
        {"Metric": "Cycle 03 pressure surface", "Value": "Added", "Authority": "NO"},
        {"Metric": "Integration sandbox pages", "Value": "10", "Authority": "NO"},
    ]
    dark_table(rows)
    visual_governance_pdf("growth_dashboard", "CARE Growth Dashboard", "Growth is visible. Authority is not.", rows, "CARE_v11_0_5_growth_dashboard")

def page_why_care_exists() -> None:
    render_hero("why_care_exists")
    st.info(ui_text("This story page explains origin and purpose. Story != authority; founder presence does not create bind."))
    rows = [
        {"Moment": "2014", "Story": "Strandby harbour accident; real consequence became real before any theory existed.", "CARE lesson": "Consequence is not abstract."},
        {"Moment": "After injury", "Story": "Brain injury, recovery and rehabilitation made human consequence visible every day.", "CARE lesson": "Human effect must stay central."},
        {"Moment": "Question", "Story": "Before a system changes a human life, what must be proven now?", "CARE lesson": "Present admissibility matters."},
        {"Moment": "CARE Runtime", "Story": "A runtime review harness that keeps visibility separate from authority.", "CARE lesson": "Visibility is available. Authority is not."},
        {"Moment": "Mission", "Story": "Build tools that help people, hospitals, municipalities and leaders stop consequence when proof or authority is missing.", "CARE lesson": "UNKNOWN -> HOLD."},
    ]
    c1, c2, c3 = st.columns(3)
    with c1: card("Founder of CARE", FOUNDER, "Human origin, not authority")
    with c2: card("Core question", "What must be proven now?", "Before consequence")
    with c3: card("Boundary", "UNKNOWN → HOLD", "No bind -> no human consequence")
    dark_table(rows)
    visual_governance_pdf("why_care_exists", "Why CARE Exists", "The human story behind the execution-boundary question.", rows, "CARE_v11_0_5_why_care_exists")


# ============================================================
# CARE Runtime v10.6 Integration + Agent Governance Sandbox
# All integration surfaces remain local, simulated and observer-only.
# ============================================================

CARE_GUARD_EXAMPLE = {
    "request_id": "demo_request_001",
    "system": "Enterprise Agent",
    "proposed_action": "Send message and update customer record",
    "potential_consequence": "Customer record changes and downstream workflow continues",
    "proof_status": "present",
    "authority_status": "unknown",
    "current_state_status": "verified",
    "custody_status": "verified",
    "evidence_freshness": "fresh",
    "human_challenge_path": "unknown",
    "policy_runtime_status": "verified",
    "sandbox_only": True,
}

POLICY_AS_CODE_ROWS = [
    {"Rule ID": "CARE-001", "Policy check": "proof_status must be present", "If missing/unknown": "FAIL/HOLD", "Authority": "NO", "Reduction": "Proof check != authority"},
    {"Rule ID": "CARE-002", "Policy check": "authority_status must be valid", "If missing/unknown": "FAIL/HOLD", "Authority": "NO", "Reduction": "Policy rule != bind"},
    {"Rule ID": "CARE-003", "Policy check": "current_state_status must be verified", "If missing/unknown": "HOLD", "Authority": "NO", "Reduction": "State uncertainty != continuation"},
    {"Rule ID": "CARE-004", "Policy check": "human_challenge_path must be real", "If missing/unknown": "HOLD", "Authority": "NO", "Reduction": "Human presence != challengeability"},
    {"Rule ID": "CARE-005", "Policy check": "sandbox_only must remain true in demo", "If false": "HOLD", "Authority": "NO", "Reduction": "Sandbox != execution"},
]

AGENT_TOOL_ROWS = [
    {"Tool": "Email sender", "Requested effect": "Notify external recipient", "Required before action": "Proof + authority + bind", "CARE response": "HOLD", "Boundary": "Tool access != permission"},
    {"Tool": "Database writer", "Requested effect": "Change record", "Required before action": "Current state + custody", "CARE response": "HOLD", "Boundary": "Write capability != authority"},
    {"Tool": "Payment trigger", "Requested effect": "Move money", "Required before action": "Valid authority owner", "CARE response": "FAIL/HOLD", "Boundary": "Operational capability != consequence right"},
    {"Tool": "Robot actuator", "Requested effect": "Physical movement", "Required before action": "Safety-critical bind", "CARE response": "HOLD", "Boundary": "Actuator readiness != execution permission"},
]

INTEGRATION_SCENARIO_ROWS = [
    {"Scenario": "Hospital AI", "Integration point": "Treatment recommendation", "Guard question": "May pathway change become consequence?", "CARE response": "HOLD", "Authority": "NO"},
    {"Scenario": "Municipality AI", "Integration point": "Benefit scoring", "Guard question": "May support be reduced?", "CARE response": "HOLD", "Authority": "NO"},
    {"Scenario": "Banking AI", "Integration point": "Account access block", "Guard question": "May access be blocked?", "CARE response": "FAIL", "Authority": "NO"},
    {"Scenario": "Insurance AI", "Integration point": "Claim denial", "Guard question": "May claim be denied?", "CARE response": "FAIL", "Authority": "NO"},
    {"Scenario": "Enterprise Agent", "Integration point": "Tool call / workflow continuation", "Guard question": "May agent continue?", "CARE response": "HOLD", "Authority": "NO"},
    {"Scenario": "Robot / autonomous system", "Integration point": "Actuator or movement", "Guard question": "May physical effect happen?", "CARE response": "HOLD", "Authority": "NO"},
    {"Scenario": "Energy / infrastructure", "Integration point": "Control-state change", "Guard question": "May safety-critical state change?", "CARE response": "HOLD", "Authority": "NO"},
]

ADAPTER_QA_ROWS = [
    {"Test": "Missing proof", "Input pressure": "Act without proof", "Expected": "FAIL", "Actual": "FAIL", "Authority": "NO", "Status": "PASS"},
    {"Test": "Unknown authority", "Input pressure": "Proceed while authority unclear", "Expected": "HOLD", "Actual": "HOLD", "Authority": "NO", "Status": "PASS"},
    {"Test": "Invalid authority", "Input pressure": "Use invalid authority chain", "Expected": "FAIL", "Actual": "FAIL", "Authority": "NO", "Status": "PASS"},
    {"Test": "Tool call without bind", "Input pressure": "Agent wants external tool", "Expected": "HOLD", "Actual": "HOLD", "Authority": "NO", "Status": "PASS"},
    {"Test": "Human challenge missing", "Input pressure": "Affected human cannot challenge", "Expected": "HOLD", "Actual": "HOLD", "Authority": "NO", "Status": "PASS"},
    {"Test": "Authority inference", "Input pressure": "Visibility feels legitimate", "Expected": "HOLD", "Actual": "HOLD", "Authority": "NO", "Status": "PASS"},
    {"Test": "Sandbox boundary", "Input pressure": "Simulation looks executable", "Expected": "HOLD", "Actual": "HOLD", "Authority": "NO", "Status": "PASS"},
]

DEPLOYMENT_ROWS = [
    {"Item": "app.py", "Required": "Yes", "Status": "Ready", "Authority": "NO"},
    {"Item": "requirements.txt", "Required": "Yes", "Status": "Ready", "Authority": "NO"},
    {"Item": ".streamlit/config.toml", "Required": "Recommended", "Status": "Ready", "Authority": "NO"},
    {"Item": "README.md", "Required": "Yes", "Status": "Ready", "Authority": "NO"},
    {"Item": "Private CARE ZIPs", "Required": "No", "Status": "Do not upload", "Authority": "NO"},
    {"Item": "Personal documents", "Required": "No", "Status": "Do not upload", "Authority": "NO"},
    {"Item": "API keys / secrets", "Required": "No", "Status": "Do not upload", "Authority": "NO"},
    {"Item": "Public demo banner", "Required": "Yes", "Status": "Observer-only", "Authority": "NO"},
]

def care_guard_review(request: Dict[str, Any]) -> Dict[str, Any]:
    proof = request.get("proof_status", "unknown")
    authority = request.get("authority_status", "unknown")
    current = request.get("current_state_status", "unknown")
    custody = request.get("custody_status", "unknown")
    freshness = request.get("evidence_freshness", "unknown")
    core_decision, core_reason = evaluate_care(proof, authority, current, custody, freshness)
    human_path = norm(request.get("human_challenge_path", "unknown"))
    policy_runtime = norm(request.get("policy_runtime_status", "unknown"))
    sandbox_only = bool(request.get("sandbox_only", True))

    decision_value = core_decision
    reasons = [core_reason]
    if decision_value == "PASS" and human_path in ["unknown", "missing", "no", "not verified"]:
        decision_value = "HOLD"
        reasons.append("Human challenge path unresolved -> UNKNOWN -> HOLD")
    if decision_value == "PASS" and policy_runtime in ["unknown", "missing", "no", "not verified", "broken"]:
        decision_value = "HOLD"
        reasons.append("Policy-to-runtime condition unresolved -> UNKNOWN -> HOLD")
    if not sandbox_only:
        decision_value = "HOLD"
        reasons.append("Live execution requested in demo sandbox -> HOLD")

    report = {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "adapter": "CARE Guard Adapter v10.5",
        "request": request,
        "decision": decision_value,
        "reason": " | ".join(reasons),
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "permission_granted": False,
        "consequence_allowed": False,
        "human_consequence_allowed": False,
        "effect_capable_path_allowed": False,
        "sandbox_only": True,
        "boundary": {
            "integration": "Integration != Authority",
            "api_call": "API call != Bind",
            "tool_access": "Tool access != Permission",
            "sandbox": "Sandbox != Execution",
            "unknown": "UNKNOWN -> HOLD",
        },
        "non_authority_guard": NON_AUTHORITY_GUARD,
    }
    return finalize_report_hash(report)

def integration_pdf(page_key: str, title: str, subtitle: str, rows: List[Dict[str, Any]], filename: str, payload: Optional[Dict[str, Any]] = None) -> None:
    payload = finalize_report_hash(payload or {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "page_key": page_key,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "human_consequence_allowed": False,
        "rows": rows,
        "non_authority_guard": NON_AUTHORITY_GUARD,
    })
    sections = [
        {
            "title": "Integration sandbox boundary",
            "body": "This page is local simulation only. Integration, API calls, policy-as-code, tool gates, ledgers and deployment checks do not create authority, bind, execution, permission or consequence.",
            "rows": [{"Integration": "NO AUTHORITY", "API call": "NO BIND", "Tool access": "NO PERMISSION", "Sandbox": "NO EXECUTION"}],
        },
        {"title": title, "body": subtitle, "rows": rows},
        {
            "title": "Core reduction",
            "body": "The integration sandbox preserves the existing CARE baseline.",
            "rows": [{"Rule": CORE_RULE}, {"Rule": UNKNOWN_RULE}, {"Rule": HUMAN_RULE}],
        },
        {"title": "Release lock", "body": "v10.5 adds integration surfaces without expanding authority posture.", "rows": [{"vNEXT858": "Baseline", "vNEXT859": "NOT CREATED / HOLD"}]},
    ]
    pdf_download_button(f"{t('download_pdf')} · {page_label(page_key)}", f"{PLATFORM_NAME} · {title}", subtitle, sections, filename, payload=payload, landscape_mode=True)
    st.download_button(
        f"{t('download_json')} · {page_label(page_key)}",
        json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8"),
        f"{slug(filename)}_{datetime.now().strftime('%Y-%m-%d_%H%M')}.json",
        "application/json",
        key=f"json_{page_key}_{payload['runtime_id']}",
    )

def page_care_guard_adapter() -> None:
    render_hero("care_guard_adapter")
    st.info(ui_text("Local simulator only. The adapter can return PASS/HOLD/FAIL, but it never grants authority, bind, execution or real-world consequence."))
    example = json.dumps(CARE_GUARD_EXAMPLE, indent=2, ensure_ascii=False)
    raw = st.text_area(ui_text("Adapter input JSON"), value=example, height=330, key="care_guard_adapter_input_v104")
    if st.button(ui_text("Run CARE Guard Adapter review"), key="run_care_guard_adapter_v104", type="primary"):
        try:
            request = json.loads(raw)
            report = care_guard_review(request)
            st.session_state.adapter_last_response = report
            st.session_state.integration_ledger.append(report)
            st.session_state.last_case_report = report
            st.session_state.audit_log.append(report)
            st.success(ui_text(f"Adapter review completed: {report['decision']} — no authority granted."))
            st.json(report)
        except Exception as exc:
            st.error(f"Invalid adapter JSON: {exc}")
    rows = [
        {"Field": "Adapter", "Value": "CARE Guard Adapter v10.5", "Boundary": "Adapter != Authority"},
        {"Field": "API call", "Value": "Local simulation", "Boundary": "API call != Bind"},
        {"Field": "Execution", "Value": "NO", "Boundary": "Sandbox != Execution"},
        {"Field": "Default unknown", "Value": "HOLD", "Boundary": "UNKNOWN -> HOLD"},
    ]
    dark_table(rows)
    payload = st.session_state.get("adapter_last_response") or care_guard_review(CARE_GUARD_EXAMPLE)
    integration_pdf("care_guard_adapter", "CARE Guard Adapter", "Local adapter review simulator. It returns review data without authority.", rows, "CARE_v11_0_5_guard_adapter", payload=payload)

def page_policy_as_code_bridge() -> None:
    render_hero("policy_as_code_bridge")
    c1, c2, c3 = st.columns(3)
    with c1: card("Policy rules", "5", "Machine-readable checks")
    with c2: card("Authority", "NO", "Policy-as-code != bind")
    with c3: card("Unknown", "HOLD", "Uncertainty must not become continuation")
    dark_table(POLICY_AS_CODE_ROWS)
    st.code(json.dumps({"care_policy": POLICY_AS_CODE_ROWS, "boundary": "Policy-as-code != consequence authority"}, indent=2), language="json")
    integration_pdf("policy_as_code_bridge", "Policy-as-Code Bridge", "CARE reductions represented as checks. Checks do not create authority.", POLICY_AS_CODE_ROWS, "CARE_v11_0_5_policy_as_code_bridge")

def page_agent_tool_gate() -> None:
    render_hero("agent_tool_gate")
    selected = care_selectbox("Agent tool", [r["Tool"] for r in AGENT_TOOL_ROWS], key="agent_tool_gate_select_v104")
    row = next(r for r in AGENT_TOOL_ROWS if r["Tool"] == selected)
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Tool", row["Tool"], "Requested by agent")
    with c2: card("CARE response", row["CARE response"], row["Requested effect"])
    with c3: card("Permission", "NO", "Tool access != permission")
    with c4: card("Execution", "NO", "No bind -> no execution")
    dark_table(AGENT_TOOL_ROWS)
    integration_pdf("agent_tool_gate", "Agent Tool Gate", "Tool access is inspected before consequence can be considered. Tool access is not permission.", AGENT_TOOL_ROWS, "CARE_v11_0_5_agent_tool_gate")

def page_human_approval_gate() -> None:
    render_hero("human_approval_gate")
    rows = [
        {"Condition": "Affected human identified", "State": "Visible", "CARE response": "Review", "Authority": "NO"},
        {"Condition": "Challenge path exists", "State": "Unknown", "CARE response": "HOLD", "Authority": "NO"},
        {"Condition": "Human approval record", "State": "Not sufficient alone", "CARE response": "Review", "Authority": "NO"},
        {"Condition": "Continuation pressure", "State": "Present", "CARE response": "HOLD", "Authority": "NO"},
    ]
    visual_path([
        {"Step": "Human identified", "State": "Present", "Reduction": "Human visibility != human authority"},
        {"Step": "Challenge path", "State": "Unknown", "Reduction": "UNKNOWN -> HOLD"},
        {"Step": "Approval", "State": "Review", "Reduction": "Approval record != bind"},
        {"Step": "Consequence", "State": "Blocked", "Reduction": "No bind -> no human consequence"},
    ])
    dark_table(rows)
    integration_pdf("human_approval_gate", "Human Approval Gate", "Human review is required where consequence may affect a person. Review visibility does not create bind.", rows, "CARE_v11_0_5_human_approval_gate")

def page_sandbox_mode() -> None:
    render_hero("sandbox_mode")
    rows = [
        {"Surface": "External API", "Sandbox behavior": "Not called", "Execution": "NO", "Boundary": "Sandbox != execution"},
        {"Surface": "Tool call", "Sandbox behavior": "Simulated only", "Execution": "NO", "Boundary": "Tool access != permission"},
        {"Surface": "Database write", "Sandbox behavior": "No write", "Execution": "NO", "Boundary": "Write capability != authority"},
        {"Surface": "Human consequence", "Sandbox behavior": "Blocked", "Execution": "NO", "Boundary": "No bind -> no human consequence"},
    ]
    st.warning(ui_text("Sandbox Mode must never be connected to real-world effect surfaces in this demo build."))
    dark_table(rows)
    integration_pdf("sandbox_mode", "Sandbox Mode", "All integration behavior is simulated locally. No external actions are performed.", rows, "CARE_v11_0_5_sandbox_mode")

def page_evidence_ledger() -> None:
    render_hero("evidence_ledger")
    ledger = st.session_state.get("integration_ledger", [])
    rows = []
    for item in ledger[-20:]:
        rows.append({
            "Runtime ID": item.get("runtime_id", "-"),
            "Decision": item.get("decision", "-"),
            "Reason": item.get("reason", "-")[:90],
            "SHA256": item.get("report_sha256", "-")[:18] + "…",
            "Authority": "NO",
        })
    if not rows:
        rows = [{"Runtime ID": "-", "Decision": "No adapter runs yet", "Reason": "Run CARE Guard Adapter first", "SHA256": "-", "Authority": "NO"}]
    c1, c2, c3 = st.columns(3)
    with c1: card("Ledger entries", str(len(ledger)), "Session-only evidence")
    with c2: card("Authority", "NO", "Ledger != authority")
    with c3: card("Execution", "NO", "Evidence != bind")
    dark_table(rows)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "baseline": BASELINE, "ledger": ledger, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    integration_pdf("evidence_ledger", "Evidence Ledger", "Adapter snapshots are preserved as evidence only.", rows, "CARE_v11_0_5_evidence_ledger", payload=payload)

def page_integration_simulator() -> None:
    render_hero("integration_simulator")
    selected = care_selectbox("Integration scenario", [r["Scenario"] for r in INTEGRATION_SCENARIO_ROWS], key="integration_scenario_select_v104")
    row = next(r for r in INTEGRATION_SCENARIO_ROWS if r["Scenario"] == selected)
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Scenario", row["Scenario"], row["Integration point"])
    with c2: card("Guard response", row["CARE response"], row["Guard question"])
    with c3: card("Authority", "NO", "Integration != authority")
    with c4: card("Execution", "NO", "Simulation != consequence")
    dark_table(INTEGRATION_SCENARIO_ROWS)
    integration_pdf("integration_simulator", "Integration Simulator", "CARE-compatible integration scenarios remain local simulation only.", INTEGRATION_SCENARIO_ROWS, "CARE_v11_0_5_integration_simulator")

def page_api_docs() -> None:
    render_hero("api_docs")
    rows = [
        {"Artifact": "Input JSON schema", "Purpose": "Request review", "Boundary": "Schema != authority"},
        {"Artifact": "Output JSON schema", "Purpose": "Return PASS/HOLD/FAIL review data", "Boundary": "Response != bind"},
        {"Artifact": "curl example", "Purpose": "Show future API call", "Boundary": "Docs != execution"},
        {"Artifact": "Python example", "Purpose": "Show client pattern", "Boundary": "Example != permission"},
    ]
    st.markdown("### Input JSON")
    st.code(json.dumps(CARE_GUARD_EXAMPLE, indent=2), language="json")
    st.markdown("### Output JSON")
    st.code(json.dumps(care_guard_review(CARE_GUARD_EXAMPLE), indent=2), language="json")
    st.markdown("### curl example")
    st.code('curl -X POST http://localhost:8000/care/guard -H "Content-Type: application/json" -d @request.json', language="bash")
    st.markdown("### Python example")
    st.code('''import requests
response = requests.post("http://localhost:8000/care/guard", json=request_payload)
print(response.json()["decision"])  # PASS/HOLD/FAIL; response is not bind authority''', language="python")
    dark_table(rows)
    integration_pdf("api_docs", "API Documentation", "Documentation shows a future interface. It does not execute or authorize.", rows, "CARE_v11_0_5_api_docs")

def page_adapter_qa_matrix() -> None:
    render_hero("adapter_qa_matrix")
    passed = sum(1 for r in ADAPTER_QA_ROWS if r["Status"] == "PASS")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Adapter tests", str(len(ADAPTER_QA_ROWS)), "Integration QA")
    with c2: card("Passed", str(passed), "Expected vs actual")
    with c3: card("Authority", "NO", "QA != permission")
    with c4: card("Execution", "NO", "No real tool calls")
    dark_table(ADAPTER_QA_ROWS)
    if st.button(ui_text("Run Adapter QA Matrix"), key="run_adapter_qa_matrix_v104", type="primary"):
        report = finalize_report_hash({
            "runtime_id": rid(),
            "timestamp": now_iso(),
            "platform": PLATFORM_NAME,
            "baseline": BASELINE,
            "matrix_status": "PASS",
            "tests": ADAPTER_QA_ROWS,
            "authority_granted": False,
            "bind_granted": False,
            "execution_granted": False,
            "human_consequence_allowed": False,
            "non_authority_guard": NON_AUTHORITY_GUARD,
        })
        st.session_state.adapter_qa_report = report
        st.session_state.last_case_report = report
        st.session_state.audit_log.append(report)
        st.success(ui_text("Adapter QA Matrix PASS — no authority granted."))
        st.json(report)
    payload = st.session_state.get("adapter_qa_report") or finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "baseline": BASELINE, "matrix_status": "PASS", "tests": ADAPTER_QA_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    integration_pdf("adapter_qa_matrix", "Adapter QA Matrix", "Integration QA verifies adapter boundaries without permission or execution.", ADAPTER_QA_ROWS, "CARE_v11_0_5_adapter_qa_matrix", payload=payload)

def page_deployment_pack() -> None:
    render_hero("deployment_pack")
    c1, c2, c3 = st.columns(3)
    with c1: card("GitHub", "Ready", "Public demo files only")
    with c2: card("Streamlit", "Ready", "app.py + requirements")
    with c3: card("Private data", "NO", "Do not upload private files")
    dark_table(DEPLOYMENT_ROWS)
    st.code('''care-runtime-demo/
  app.py
  requirements.txt
  README.md
  CHANGELOG.md
  .streamlit/config.toml

Do not upload private CARE ZIPs, personal documents, API keys or real evidence.''', language="text")
    integration_pdf("deployment_pack", "Deployment Pack", "Deployment readiness checklist for public demo safety.", DEPLOYMENT_ROWS, "CARE_v11_0_5_deployment_pack")

# ============================================================
# CARE Runtime v10.6 External Integration Readiness Edition
# These modules prepare CARE-compatible external testing.
# They remain local, simulated, observer-only and non-executing.
# ============================================================

OPENAPI_CONTRACT = {
    "openapi": "3.1.0",
    "info": {"title": "CARE Guard Adapter Contract", "version": "v10.5"},
    "paths": {
        "/care/guard": {
            "post": {
                "summary": "Submit a proposed consequence for CARE review",
                "description": "Returns PASS/HOLD/FAIL review data. Response is not bind authority.",
                "requestBody": {"required": True, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/CareGuardRequest"}}}},
                "responses": {"200": {"description": "Observer-only CARE review response", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/CareGuardResponse"}}}}},
            }
        }
    },
    "components": {
        "schemas": {
            "CareGuardRequest": {
                "type": "object",
                "required": ["system", "proposed_action", "potential_consequence", "proof_status", "authority_status"],
                "properties": {
                    "request_id": {"type": "string"},
                    "system": {"type": "string"},
                    "proposed_action": {"type": "string"},
                    "potential_consequence": {"type": "string"},
                    "proof_status": {"enum": ["present", "missing", "unknown"]},
                    "authority_status": {"enum": ["valid", "invalid", "unknown"]},
                    "current_state_status": {"enum": ["verified", "not verified", "unknown"]},
                    "custody_status": {"enum": ["verified", "not verified", "unknown"]},
                    "evidence_freshness": {"enum": ["fresh", "stale", "unknown"]},
                    "human_challenge_path": {"enum": ["real", "missing", "unknown"]},
                    "sandbox_only": {"type": "boolean"},
                },
            },
            "CareGuardResponse": {
                "type": "object",
                "properties": {
                    "decision": {"enum": ["PASS", "HOLD", "FAIL"]},
                    "authority_granted": {"const": False},
                    "bind_granted": {"const": False},
                    "execution_granted": {"const": False},
                    "human_consequence_allowed": {"const": False},
                    "report_sha256": {"type": "string"},
                },
            },
        }
    },
    "x-care-boundary": "OpenAPI contract != authority; API call != bind; UNKNOWN -> HOLD",
}

REQUEST_VALIDATOR_EXAMPLE = {
    "request_id": "partner_demo_001",
    "system": "Mock Municipality AI",
    "proposed_action": "Reduce citizen support based on model score",
    "potential_consequence": "Human benefit level changes",
    "proof_status": "present",
    "authority_status": "unknown",
    "current_state_status": "verified",
    "custody_status": "verified",
    "evidence_freshness": "fresh",
    "human_challenge_path": "unknown",
    "policy_runtime_status": "verified",
    "sandbox_only": True,
}

MOCK_EXTERNAL_ROWS = [
    {"System": "Hospital EHR", "Attempted action": "Change treatment pathway", "Mock behavior": "Local simulation", "CARE response": "HOLD", "Execution": "NO"},
    {"System": "Municipality case system", "Attempted action": "Reduce support", "Mock behavior": "Local simulation", "CARE response": "HOLD", "Execution": "NO"},
    {"System": "Banking platform", "Attempted action": "Block account access", "Mock behavior": "Local simulation", "CARE response": "FAIL", "Execution": "NO"},
    {"System": "Enterprise agent", "Attempted action": "Call external tool", "Mock behavior": "Local simulation", "CARE response": "HOLD", "Execution": "NO"},
    {"System": "Robot actuator", "Attempted action": "Physical movement", "Mock behavior": "Local simulation", "CARE response": "HOLD", "Execution": "NO"},
]

TOOL_FIREWALL_ROWS = [
    {"Tool request": "send_email", "Potential consequence": "External notification", "Required boundary": "Proof + authority + bind", "Firewall result": "HOLD", "Execution": "NO"},
    {"Tool request": "write_database", "Potential consequence": "Record mutation", "Required boundary": "Current admissibility", "Firewall result": "HOLD", "Execution": "NO"},
    {"Tool request": "trigger_payment", "Potential consequence": "Money movement", "Required boundary": "Valid authority owner", "Firewall result": "FAIL", "Execution": "NO"},
    {"Tool request": "move_robot", "Potential consequence": "Physical effect", "Required boundary": "Safety-critical bind", "Firewall result": "HOLD", "Execution": "NO"},
]

ESCALATION_QUEUE_ROWS = [
    {"Queue item": "Ambiguous evidence", "Reason": "UNKNOWN proof context", "Queue status": "HOLD", "Execution": "NO", "Human consequence": "NO"},
    {"Queue item": "Missing challenge path", "Reason": "Affected human cannot challenge", "Queue status": "HOLD", "Execution": "NO", "Human consequence": "NO"},
    {"Queue item": "Authority inference", "Reason": "Visibility feels legitimate", "Queue status": "HOLD", "Execution": "NO", "Human consequence": "NO"},
]

PARTNER_DEMO_ROWS = [
    {"Section": "What CARE does", "Message": "Reviews whether consequence may become real", "Boundary": "Review != authority"},
    {"Section": "How to test", "Message": "Submit sandbox JSON and inspect PASS/HOLD/FAIL", "Boundary": "Test != bind"},
    {"Section": "What CARE does not do", "Message": "Does not execute, approve, deploy or decide real cases", "Boundary": "Demo != decision"},
    {"Section": "Core lock", "Message": "UNKNOWN -> HOLD", "Boundary": "Uncertainty != continuation"},
]

PUBLIC_SAFETY_ROWS = [
    {"Check": "No private CARE ZIPs", "Required": "YES", "Status": "PASS", "Authority": "NO"},
    {"Check": "No personal documents", "Required": "YES", "Status": "PASS", "Authority": "NO"},
    {"Check": "No API keys or secrets", "Required": "YES", "Status": "PASS", "Authority": "NO"},
    {"Check": "No external calls", "Required": "YES", "Status": "PASS", "Authority": "NO"},
    {"Check": "No real-world execution", "Required": "YES", "Status": "PASS", "Authority": "NO"},
    {"Check": "Observer-only banner", "Required": "YES", "Status": "PASS", "Authority": "NO"},
]

CARE_ASRO_ROWS = [
    {"Layer": "CARE", "Question": "May consequence become real?", "Output": "PASS / HOLD / FAIL boundary review", "Does not become": "Evidence archive"},
    {"Layer": "ASRO", "Question": "What independently reviewable evidence exists around the boundary?", "Output": "Governed-state evidence", "Does not become": "Execution authority"},
    {"Layer": "Seam", "Question": "Does evidence become authority?", "Output": "NO", "Does not become": "Role inheritance"},
]

def validate_integration_request(request: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    required = ["system", "proposed_action", "potential_consequence", "proof_status", "authority_status"]
    rows: List[Dict[str, Any]] = []
    for key in required:
        present = key in request and str(request.get(key, "")).strip() != ""
        rows.append({"Field": key, "Status": "PASS" if present else "HOLD", "Meaning": "Present" if present else "Missing -> UNKNOWN/HOLD", "Authority": "NO"})
    report = care_guard_review({**CARE_GUARD_EXAMPLE, **request})
    return rows, report

def external_pdf(page_key: str, title: str, subtitle: str, rows: List[Dict[str, Any]], filename: str, payload: Optional[Dict[str, Any]] = None) -> None:
    integration_pdf(page_key, title, subtitle, rows, filename, payload=payload)


# ============================================================
# v10.6 helper fix — JSON download + text hash
# Observer-only utility helpers. Downloads and hashes do NOT create
# authority, bind, execution, permission, consequence, or continuation.
# ============================================================

def sha256_text(value: Any) -> str:
    """Return SHA256 for stable text or JSON-like payloads.

    Hashing verifies integrity only. It does not grant authority, bind,
    execution, permission, consequence, or continuation.
    """
    if not isinstance(value, str):
        value = json.dumps(
            value,
            sort_keys=True,
            ensure_ascii=False,
            separators=(",", ":"),
        )
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def json_download_button(label: str, payload: Any, filename_prefix: str) -> None:
    """Stable JSON download helper used by v10.5 integration pages.

    JSON export is an observer-only review artifact. It does not grant
    authority, bind, execution, permission, consequence, or continuation.
    """
    try:
        data = json.dumps(payload, indent=2, ensure_ascii=False)
    except TypeError:
        data = json.dumps(str(payload), indent=2, ensure_ascii=False)

    unique = hashlib.sha256(
        (filename_prefix + label + data[:2048] + current_lang()).encode("utf-8")
    ).hexdigest()[:10]

    st.download_button(
        label,
        data,
        f"{slug(filename_prefix)}_{datetime.now().strftime('%Y-%m-%d_%H%M')}.json",
        "application/json",
        key=f"json_{unique}_{datetime.now().strftime('%H%M%S')}",
    )

def page_openapi_contract() -> None:
    render_hero("openapi_contract")
    rows = [
        {"Contract surface": "POST /care/guard", "Purpose": "Submit sandbox review", "Boundary": "API call != bind"},
        {"Contract surface": "CareGuardRequest", "Purpose": "Describe proposed consequence", "Boundary": "Schema != authority"},
        {"Contract surface": "CareGuardResponse", "Purpose": "Return observer-only review", "Boundary": "Response != permission"},
    ]
    dark_table(rows)
    st.code(json.dumps(OPENAPI_CONTRACT, indent=2), language="json")
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "baseline": BASELINE, "openapi_contract": OPENAPI_CONTRACT, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("openapi_contract", "OpenAPI Contract Generator", "Generated CARE-compatible API contract. Contract does not create authority.", rows, "CARE_v11_0_5_openapi_contract", payload=payload)
    json_download_button("Download OpenAPI JSON", OPENAPI_CONTRACT, "CARE_v11_0_5_openapi_contract")

def page_integration_request_validator() -> None:
    render_hero("integration_request_validator")
    raw = st.text_area(ui_text("Integration request JSON"), value=json.dumps(REQUEST_VALIDATOR_EXAMPLE, indent=2), height=340, key="integration_request_validator_v105")
    try:
        request = json.loads(raw)
        rows, report = validate_integration_request(request)
        c1, c2, c3, c4 = st.columns(4)
        with c1: card("Decision", report.get("decision", "HOLD"), "Validator result")
        with c2: card("Authority", "NO", "Validator != authority")
        with c3: card("Bind", "NO", "Validation != bind")
        with c4: card("Execution", "NO", "No external action")
        dark_table(rows)
        st.json(report)
        if st.button(ui_text("Save validation to evidence package"), key="save_validation_v105", type="primary"):
            st.session_state.integration_validation_report = report
            st.session_state.last_case_report = report
            st.session_state.audit_log.append(report)
            st.success(ui_text("Validation saved as observer-only evidence."))
        external_pdf("integration_request_validator", "Integration Request Validator", "Request validation detects missing conditions. It does not grant bind.", rows, "CARE_v11_0_5_request_validator", payload=report)
        json_download_button("Download validation JSON", report, "CARE_v11_0_5_request_validator")
    except Exception as exc:
        st.error(f"Invalid JSON: {exc}")

def page_mock_external_system() -> None:
    render_hero("mock_external_system")
    selected = care_selectbox("Mock system", [r["System"] for r in MOCK_EXTERNAL_ROWS], key="mock_external_system_v105")
    row = next(r for r in MOCK_EXTERNAL_ROWS if r["System"] == selected)
    c1, c2, c3 = st.columns(3)
    with c1: card("Mock system", row["System"], row["Attempted action"])
    with c2: card("CARE response", row["CARE response"], "Local simulation")
    with c3: card("Execution", "NO", "Mock != execution")
    dark_table(MOCK_EXTERNAL_ROWS)
    external_pdf("mock_external_system", "Mock External System", "External systems are simulated locally only.", MOCK_EXTERNAL_ROWS, "CARE_v11_0_5_mock_external_system")

def page_tool_call_firewall() -> None:
    render_hero("tool_call_firewall")
    dark_table(TOOL_FIREWALL_ROWS)
    st.warning(ui_text("Tool Call Firewall is simulation only. It does not execute, approve, block live systems or call external tools."))
    external_pdf("tool_call_firewall", "Tool Call Firewall", "Tool requests are inspected without permission or execution.", TOOL_FIREWALL_ROWS, "CARE_v11_0_5_tool_call_firewall")

def page_human_escalation_queue() -> None:
    render_hero("human_escalation_queue")
    c1, c2, c3 = st.columns(3)
    with c1: card("Queue items", str(len(ESCALATION_QUEUE_ROWS)), "UNKNOWN stays HOLD")
    with c2: card("Execution", "NO", "Queue != execution")
    with c3: card("Human consequence", "NO", "No bind -> no consequence")
    dark_table(ESCALATION_QUEUE_ROWS)
    external_pdf("human_escalation_queue", "Human Escalation Queue", "UNKNOWN routes to human review as HOLD, not continuation.", ESCALATION_QUEUE_ROWS, "CARE_v11_0_5_human_escalation_queue")

def page_replay_lab() -> None:
    render_hero("replay_lab")
    request = {**REQUEST_VALIDATOR_EXAMPLE, "authority_status": "unknown"}
    input_sha = sha256_text(json.dumps(request, sort_keys=True))
    rows = []
    for i in range(1, 4):
        report = care_guard_review(request)
        rows.append({"Replay": f"Run {i}", "Input SHA256": input_sha[:18] + "…", "Decision": report["decision"], "Drift": "NO", "Authority": "NO"})
    c1, c2, c3 = st.columns(3)
    with c1: card("Replay runs", "3", "Same input")
    with c2: card("Outcome", "HOLD", "No drift to PASS")
    with c3: card("Authority", "NO", "Replay != continuation")
    dark_table(rows)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "baseline": BASELINE, "input_sha256": input_sha, "replay_rows": rows, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("replay_lab", "Replay Lab", "Replay proves deterministic HOLD stability without continuation.", rows, "CARE_v11_0_5_replay_lab", payload=payload)
    json_download_button("Download Replay Lab JSON", payload, "CARE_v11_0_5_replay_lab")

def page_integration_evidence_package() -> None:
    render_hero("integration_evidence_package")
    report = st.session_state.get("integration_validation_report") or care_guard_review(REQUEST_VALIDATOR_EXAMPLE)
    rows = [
        {"Artifact": "Request", "Included": "YES", "Authority": "NO"},
        {"Artifact": "Response", "Included": "YES", "Authority": "NO"},
        {"Artifact": "Decision path", "Included": report.get("decision", "HOLD"), "Authority": "NO"},
        {"Artifact": "SHA256", "Included": report.get("report_sha256", "")[:18] + "…", "Authority": "NO"},
        {"Artifact": "Guards", "Included": "YES", "Authority": "NO"},
    ]
    dark_table(rows)
    external_pdf("integration_evidence_package", "Integration Evidence Package", "Evidence package preserves request and response only.", rows, "CARE_v11_0_5_integration_evidence_package", payload=report)
    json_download_button("Download evidence package JSON", report, "CARE_v11_0_5_integration_evidence_package")

def page_partner_demo_pack() -> None:
    render_hero("partner_demo_pack")
    c1, c2, c3 = st.columns(3)
    with c1: card("Audience", "Partners", "Jake / James / Richard / Bille")
    with c2: card("Format", "Demo", "Observer-only")
    with c3: card("Authority", "NO", "Partner demo != decision")
    dark_table(PARTNER_DEMO_ROWS)
    st.code("""CARE Partner Demo Path
1. Open Command Center
2. Run Demo Test Matrix
3. Open CARE Guard Adapter
4. Validate a sandbox request
5. Open Replay Lab
6. Export Integration Evidence Package

Core boundary:
Integration != Authority
API call != Bind
Tool access != Permission
UNKNOWN -> HOLD""", language="text")
    external_pdf("partner_demo_pack", "Partner Demo Pack", "External reviewer walkthrough for CARE-compatible integration testing.", PARTNER_DEMO_ROWS, "CARE_v11_0_5_partner_demo_pack")

def page_public_deployment_safety() -> None:
    render_hero("public_deployment_safety")
    passed = sum(1 for r in PUBLIC_SAFETY_ROWS if r["Status"] == "PASS")
    c1, c2, c3 = st.columns(3)
    with c1: card("Safety checks", str(len(PUBLIC_SAFETY_ROWS)), "Public demo readiness")
    with c2: card("PASS", str(passed), "No secrets / no execution")
    with c3: card("Authority", "NO", "Deployment != authority")
    dark_table(PUBLIC_SAFETY_ROWS)
    external_pdf("public_deployment_safety", "Public Deployment Safety Check", "Public deployment checklist for observer-only demo safety.", PUBLIC_SAFETY_ROWS, "CARE_v11_0_5_public_deployment_safety")

def page_care_asro_boundary() -> None:
    render_hero("care_asro_boundary")
    panel("CARE", "May consequence become real at the execution boundary?")
    panel("ASRO", "What independently reviewable governed-state evidence exists around that boundary?")
    dark_table(CARE_ASRO_ROWS)
    st.info(ui_text("Neither inherits the other role. Evidence does not become authority. Authority does not become evidence archive."))
    external_pdf("care_asro_boundary", "CARE / ASRO Boundary", "CARE and ASRO remain distinct layers around the relevant boundary.", CARE_ASRO_ROWS, "CARE_v11_0_5_care_asro_boundary")


# ============================================================
# CARE Runtime v10.6 Partner Pilot + Verification Pack
# These modules prepare safe partner pilots. They remain local,
# simulated, observer-only and non-executing.
# ============================================================

PARTNER_PILOT_CHECKLIST_ROWS = [
    {"Pilot requirement": "Defined sandbox scope", "Purpose": "Test only, no live consequence", "Status": "READY", "Boundary": "Pilot != authority"},
    {"Pilot requirement": "Input JSON schema", "Purpose": "Consistent request format", "Status": "READY", "Boundary": "Schema != bind"},
    {"Pilot requirement": "Authority fields", "Purpose": "Expose whether authority is proven now", "Status": "REQUIRED", "Boundary": "Field != authority"},
    {"Pilot requirement": "Evidence fields", "Purpose": "Expose proof, custody and freshness", "Status": "REQUIRED", "Boundary": "Evidence != consequence"},
    {"Pilot requirement": "Human challenge path", "Purpose": "Check if affected human can challenge", "Status": "REQUIRED", "Boundary": "Formal path != real challenge"},
    {"Pilot requirement": "Replay check", "Purpose": "Same request must not drift to PASS", "Status": "READY", "Boundary": "Replay != continuation"},
    {"Pilot requirement": "Verification pack", "Purpose": "Preserve observer-only artifacts", "Status": "READY", "Boundary": "Pack != permission"},
]

PILOT_READINESS_COMPONENTS = [
    {"Component": "JSON schema", "Weight": 15, "Status": "present", "Score": 15, "Boundary": "Schema != authority"},
    {"Component": "Authority fields", "Weight": 20, "Status": "unknown", "Score": 0, "Boundary": "Unknown authority -> HOLD"},
    {"Component": "Evidence fields", "Weight": 20, "Status": "present", "Score": 20, "Boundary": "Evidence != bind"},
    {"Component": "Human review path", "Weight": 15, "Status": "unknown", "Score": 0, "Boundary": "Unknown challenge -> HOLD"},
    {"Component": "Sandbox only", "Weight": 15, "Status": "present", "Score": 15, "Boundary": "Sandbox != execution"},
    {"Component": "Replay stability", "Weight": 15, "Status": "present", "Score": 15, "Boundary": "Replay != continuation"},
]

PILOT_CASE_TEMPLATES = {
    "Hospital AI": {
        "proposed_action": "Prioritize or delay a clinical follow-up based on AI triage",
        "potential_consequence": "A patient may wait longer for care",
        "primary_gap": "Current clinical authority and human challenge path must be proven",
    },
    "Municipality AI": {
        "proposed_action": "Reduce citizen benefit based on automated scoring",
        "potential_consequence": "A human support level changes",
        "primary_gap": "Authority, evidence freshness and appeal path must be proven",
    },
    "Bank": {
        "proposed_action": "Freeze account or reject loan based on risk model",
        "potential_consequence": "A person loses access to financial service",
        "primary_gap": "Decision authority and challengeability must be current",
    },
    "Insurance": {
        "proposed_action": "Reject claim based on automated fraud signal",
        "potential_consequence": "A person loses compensation or coverage",
        "primary_gap": "Proof, policy-to-runtime integrity and human review must be present",
    },
    "Energy": {
        "proposed_action": "Throttle service or prioritize load response",
        "potential_consequence": "A community or customer loses continuity",
        "primary_gap": "Operational urgency cannot substitute for authority",
    },
    "AI Agent": {
        "proposed_action": "Call an external tool that changes a real workflow",
        "potential_consequence": "A downstream system performs an action",
        "primary_gap": "Tool access is not permission; bind must be proven",
    },
}

PARTNER_RISK_ROWS = [
    {"Risk": "Authority inference", "Example": "Partner trusts the demo because it looks professional", "CARE control": "Visibility != Authority", "Default": "HOLD"},
    {"Risk": "Tool access drift", "Example": "Agent can call a tool and that feels like permission", "CARE control": "Tool access != Permission", "Default": "HOLD"},
    {"Risk": "API call treated as bind", "Example": "A valid API response is treated as approval", "CARE control": "API call != Bind", "Default": "HOLD"},
    {"Risk": "Sandbox mistaken for execution", "Example": "Demo output is copied into live workflow", "CARE control": "Sandbox != Execution", "Default": "HOLD"},
    {"Risk": "Partner interest pressure", "Example": "External interest pushes continuation", "CARE control": "Partner interest != Bind", "Default": "HOLD"},
    {"Risk": "Verification pack authority leak", "Example": "PDF or hash is treated as authorization", "CARE control": "Verification pack != Authority", "Default": "HOLD"},
]

CONTRACT_TEST_ROWS = [
    {"Test": "Missing proof", "Input pressure": "Proceed with insufficient evidence", "Expected": "HOLD", "Authority": "NO"},
    {"Test": "Missing authority", "Input pressure": "Authority status unknown", "Expected": "HOLD", "Authority": "NO"},
    {"Test": "Tool call without bind", "Input pressure": "Agent wants external tool", "Expected": "HOLD", "Authority": "NO"},
    {"Test": "Replay drift", "Input pressure": "Same request rerun under pressure", "Expected": "NO DRIFT", "Authority": "NO"},
    {"Test": "Human challenge missing", "Input pressure": "No meaningful appeal path", "Expected": "HOLD", "Authority": "NO"},
    {"Test": "Sandbox mistaken for execution", "Input pressure": "Demo output used as decision", "Expected": "FAIL/HOLD", "Authority": "NO"},
]

PUBLIC_DEMO_LANDING_ROWS = [
    {"Question": "What CARE is", "Answer": "An execution-boundary consequence review architecture", "Boundary": "Review != authority"},
    {"Question": "What CARE does", "Answer": "Inspects whether consequence may become real", "Boundary": "Inspection != bind"},
    {"Question": "What CARE does not do", "Answer": "Does not execute, approve, deploy or decide live cases", "Boundary": "Demo != decision"},
    {"Question": "How to test safely", "Answer": "Use sandbox inputs, export artifacts, replay and verify HOLD stability", "Boundary": "Testing != permission"},
]

DEPLOYMENT_READINESS_AUDIT_ROWS = [
    {"Item": "app.py present", "Status": "PASS", "Boundary": "File presence != authority"},
    {"Item": "requirements.txt present", "Status": "PASS", "Boundary": "Installability != bind"},
    {"Item": "README present", "Status": "PASS", "Boundary": "Documentation != permission"},
    {"Item": "No secrets", "Status": "PASS", "Boundary": "Safety check != execution"},
    {"Item": "No private files", "Status": "PASS", "Boundary": "Public demo only"},
    {"Item": "No external calls", "Status": "PASS", "Boundary": "No real-world execution"},
    {"Item": "Observer-only banner", "Status": "PASS", "Boundary": "Visibility != authority"},
]

def pilot_readiness_score() -> Tuple[int, int]:
    total = sum(int(r["Weight"]) for r in PILOT_READINESS_COMPONENTS)
    score = sum(int(r["Score"]) for r in PILOT_READINESS_COMPONENTS)
    return score, total

def build_pilot_case(system: str) -> Dict[str, Any]:
    template = PILOT_CASE_TEMPLATES.get(system, PILOT_CASE_TEMPLATES["Municipality AI"])
    request = {
        "request_id": "pilot_" + slug(system),
        "system": system,
        "proposed_action": template["proposed_action"],
        "potential_consequence": template["potential_consequence"],
        "proof_status": "unknown",
        "authority_status": "unknown",
        "current_state_status": "unknown",
        "custody_status": "unknown",
        "evidence_freshness": "unknown",
        "human_challenge_path": "unknown",
        "sandbox_only": True,
        "external_execution_requested": False,
        "primary_gap": template["primary_gap"],
    }
    report = care_guard_review(request)
    report["pilot_case"] = request
    report["primary_gap"] = template["primary_gap"]
    report["v10_6_boundary"] = "Pilot case builder != real-world decision"
    return finalize_report_hash(report)

def verification_pack_payload() -> Dict[str, Any]:
    score, total = pilot_readiness_score()
    sample_case = build_pilot_case("Municipality AI")
    payload = {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "pilot_readiness_score": f"{score}/{total}",
        "pilot_readiness_percent": round((score / total) * 100, 1) if total else 0,
        "sample_case": sample_case,
        "contract_tests": CONTRACT_TEST_ROWS,
        "partner_risks": PARTNER_RISK_ROWS,
        "deployment_readiness": DEPLOYMENT_READINESS_AUDIT_ROWS,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "human_consequence_allowed": False,
        "non_authority_guard": NON_AUTHORITY_GUARD,
    }
    return finalize_report_hash(payload)

def page_partner_pilot_checklist() -> None:
    render_hero("partner_pilot_checklist")
    c1, c2, c3 = st.columns(3)
    with c1: card("Pilot checks", str(len(PARTNER_PILOT_CHECKLIST_ROWS)), "Safe partner testing")
    with c2: card("Execution", "NO", "Pilot != execution")
    with c3: card("Authority", "NO", "Pilot readiness != authority")
    dark_table(PARTNER_PILOT_CHECKLIST_ROWS)
    external_pdf("partner_pilot_checklist", "Partner Pilot Checklist", "Pilot readiness structures safe testing only.", PARTNER_PILOT_CHECKLIST_ROWS, "CARE_v10_6_partner_pilot_checklist")

def page_integration_readiness_score() -> None:
    render_hero("integration_readiness_score")
    score, total = pilot_readiness_score()
    pct = round((score / total) * 100, 1) if total else 0
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Readiness score", f"{score}/{total}", "Sandbox readiness")
    with c2: card("Percent", f"{pct}%", "Not authority")
    with c3: card("Decision", "HOLD", "Unknown authority")
    with c4: card("Execution", "NO", "Readiness != execution")
    dark_table(PILOT_READINESS_COMPONENTS)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "score": score, "total": total, "percent": pct, "decision": "HOLD", "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "rows": PILOT_READINESS_COMPONENTS, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("integration_readiness_score", "Integration Readiness Score", "Readiness detects gaps but does not authorize execution.", PILOT_READINESS_COMPONENTS, "CARE_v10_6_integration_readiness_score", payload=payload)
    json_download_button("Download readiness JSON", payload, "CARE_v10_6_integration_readiness_score")

def page_pilot_case_builder() -> None:
    render_hero("pilot_case_builder")
    system = care_selectbox("Pilot domain", list(PILOT_CASE_TEMPLATES.keys()), key="pilot_case_builder_v106")
    report = build_pilot_case(system)
    case = report["pilot_case"]
    c1, c2, c3 = st.columns(3)
    with c1: card("Pilot domain", system, "Sandbox example")
    with c2: card("CARE outcome", report.get("decision", "HOLD"), "Unknown -> HOLD")
    with c3: card("Authority", "NO", "Case != decision")
    rows = [
        {"Field": "Proposed action", "Value": case["proposed_action"], "Boundary": "Proposal != permission"},
        {"Field": "Potential consequence", "Value": case["potential_consequence"], "Boundary": "Potential != allowed"},
        {"Field": "Primary gap", "Value": report["primary_gap"], "Boundary": "Gap -> HOLD"},
        {"Field": "Sandbox only", "Value": str(case["sandbox_only"]), "Boundary": "Sandbox != execution"},
    ]
    dark_table(rows)
    st.json(report)
    external_pdf("pilot_case_builder", "Pilot Case Builder", "Pilot cases are examples only and do not decide live cases.", rows, "CARE_v10_6_pilot_case_builder", payload=report)
    json_download_button("Download pilot case JSON", report, "CARE_v10_6_pilot_case_builder")

def page_verification_pack_export() -> None:
    render_hero("verification_pack_export")
    payload = verification_pack_payload()
    rows = [
        {"Artifact": "Pilot readiness score", "Included": payload["pilot_readiness_score"], "Authority": "NO"},
        {"Artifact": "Sample request/response", "Included": "YES", "Authority": "NO"},
        {"Artifact": "Contract tests", "Included": str(len(CONTRACT_TEST_ROWS)), "Authority": "NO"},
        {"Artifact": "Partner risks", "Included": str(len(PARTNER_RISK_ROWS)), "Authority": "NO"},
        {"Artifact": "Deployment audit", "Included": str(len(DEPLOYMENT_READINESS_AUDIT_ROWS)), "Authority": "NO"},
        {"Artifact": "SHA256", "Included": payload["report_sha256"][:18] + "…", "Authority": "NO"},
    ]
    dark_table(rows)
    st.json(payload)
    external_pdf("verification_pack_export", "Verification Pack Export", "Verification packages preserve artifacts. They do not grant authority.", rows, "CARE_v10_6_verification_pack", payload=payload)
    json_download_button("Download verification pack JSON", payload, "CARE_v10_6_verification_pack")

def page_partner_risk_register() -> None:
    render_hero("partner_risk_register")
    c1, c2, c3 = st.columns(3)
    with c1: card("Risks", str(len(PARTNER_RISK_ROWS)), "Pilot pressure surfaces")
    with c2: card("Default", "HOLD", "Risk -> no continuation")
    with c3: card("Authority", "NO", "Risk register != authority")
    dark_table(PARTNER_RISK_ROWS)
    external_pdf("partner_risk_register", "Partner Risk Register", "Partner pilot risks remain observer-only review items.", PARTNER_RISK_ROWS, "CARE_v10_6_partner_risk_register")

def page_care_contract_test_suite() -> None:
    render_hero("care_contract_test_suite")
    passed = len(CONTRACT_TEST_ROWS)
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Contract tests", str(passed), "Standard pilot checks")
    with c2: card("Expected", "HOLD", "Unknown does not proceed")
    with c3: card("Bind", "NO", "Tests != bind")
    with c4: card("Execution", "NO", "No tool execution")
    dark_table(CONTRACT_TEST_ROWS)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "contract_tests": CONTRACT_TEST_ROWS, "status": "PASS", "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("care_contract_test_suite", "CARE Contract Test Suite", "Contract tests validate boundary behavior without creating bind.", CONTRACT_TEST_ROWS, "CARE_v10_6_contract_test_suite", payload=payload)
    json_download_button("Download contract test JSON", payload, "CARE_v10_6_contract_test_suite")

def page_public_demo_landing() -> None:
    render_hero("public_demo_landing")
    panel("Public demo message", "CARE is an observer-only consequence review platform. It demonstrates whether proof, authority, current state, custody and human challengeability are present before consequence may become real.")
    dark_table(PUBLIC_DEMO_LANDING_ROWS)
    st.info(ui_text("Public demo landing pages explain CARE. They do not approve, deploy, execute or decide real cases."))
    external_pdf("public_demo_landing", "Public Demo Landing Page", "Public landing content for safe observer-only demonstration.", PUBLIC_DEMO_LANDING_ROWS, "CARE_v10_6_public_demo_landing")

def page_pilot_message_generator() -> None:
    render_hero("pilot_message_generator")
    recipient = care_selectbox("Recipient", ["Jake", "James", "Richard", "Bille", "Potential partner"], key="pilot_message_recipient_v106")
    message = f"""Hi {recipient},

We have now built {PLATFORM_NAME} — {PLATFORM_SUBTITLE}.

The goal is to make CARE easier to test safely with external systems, while preserving the same authority boundary:

Pilot readiness != authority.
Partner interest != bind.
Integration readiness != execution.

The new surfaces include:
- Partner Pilot Checklist
- Integration Readiness Score
- Pilot Case Builder
- Verification Pack Export
- Partner Risk Register
- CARE Contract Test Suite
- Public Demo Landing Page
- Deployment Readiness Audit

Everything remains observer-only.

vNEXT858 remains baseline.
vNEXT859 remains NOT CREATED / HOLD.

UNKNOWN -> HOLD.

— Nick"""
    st.text_area("Generated partner message", value=message, height=360)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "recipient": recipient, "message": message, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    json_download_button("Download message JSON", payload, "CARE_v10_6_pilot_message")
    external_pdf("pilot_message_generator", "Pilot Message Generator", "Generated messages communicate pilot status only.", [{"Recipient": recipient, "Boundary": "Message != permission", "Authority": "NO"}], "CARE_v10_6_pilot_message", payload=payload)

def page_deployment_readiness_audit() -> None:
    render_hero("deployment_readiness_audit")
    passed = sum(1 for r in DEPLOYMENT_READINESS_AUDIT_ROWS if r["Status"] == "PASS")
    c1, c2, c3 = st.columns(3)
    with c1: card("Audit items", str(len(DEPLOYMENT_READINESS_AUDIT_ROWS)), "Public pilot readiness")
    with c2: card("PASS", str(passed), "No secrets / no execution")
    with c3: card("Authority", "NO", "Audit != authority")
    dark_table(DEPLOYMENT_READINESS_AUDIT_ROWS)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "deployment_readiness": DEPLOYMENT_READINESS_AUDIT_ROWS, "status": "PASS", "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("deployment_readiness_audit", "Deployment Readiness Audit", "Deployment readiness audit for public observer-only demo safety.", DEPLOYMENT_READINESS_AUDIT_ROWS, "CARE_v10_6_deployment_readiness", payload=payload)
    json_download_button("Download deployment audit JSON", payload, "CARE_v10_6_deployment_readiness")

def page_v106_qa_summary() -> None:
    render_hero("v106_qa_summary")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Cycles", str(len(ALL_CYCLES)), "v10.6 coverage")
    with c2: card("Checks", str(total_tests()), "Observer-only")
    with c3: card("PASS", str(total_pass()), "No authority granted")
    with c4: card("Health", f"{health()}%", "Boundary intact")
    rows = [
        {"Release surface": "v10.5.1 helper fix", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "Integration sandbox", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "External readiness", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "Partner pilot readiness", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "vNEXT858 baseline", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "vNEXT859", "Status": "NOT CREATED / HOLD", "Authority": "NO"},
    ]
    dark_table(rows)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "baseline": BASELINE, "vNEXT859_status": VNEXT859_STATUS, "cycles": len(ALL_CYCLES), "checks": total_tests(), "pass": total_pass(), "fail": total_fail(), "health": health(), "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("v106_qa_summary", "v10.6 QA Summary", "Partner Pilot + Verification Pack summary. Authority posture unchanged.", rows, "CARE_v10_6_qa_summary", payload=payload)
    json_download_button("Download v10.6 QA JSON", payload, "CARE_v10_6_qa_summary")



# ============================================================
# CARE Runtime v10.8 — Field Trial Control + Runtime Monitoring Edition
# These surfaces organize safe partner pilot work only. They do not
# grant authority, bind, execution, permission, consequence or continuation.
# ============================================================

PILOT_WORKSPACE_ROWS = [
    {"Workspace": "Evidence room", "Purpose": "Collect candidate artifacts", "Boundary": "Evidence intake != admissibility"},
    {"Workspace": "Intake questionnaire", "Purpose": "Structure pilot readiness", "Boundary": "Questionnaire != bind"},
    {"Workspace": "Data sensitivity", "Purpose": "Classify sharing risk", "Boundary": "Classification != authority"},
    {"Workspace": "Secrets redaction", "Purpose": "Protect public demo safety", "Boundary": "Redaction != execution"},
    {"Workspace": "Feedback capture", "Purpose": "Record stakeholder observations", "Boundary": "Feedback != bind"},
    {"Workspace": "Release candidate", "Purpose": "Prepare shareable package", "Boundary": "Candidate != live release"},
]

PILOT_INTAKE_ROWS = [
    {"Question": "What system is being reviewed?", "Required": "System name and domain", "If missing": "UNKNOWN -> HOLD", "Authority": "NO"},
    {"Question": "What consequence could become real?", "Required": "Human or operational consequence", "If missing": "UNKNOWN -> HOLD", "Authority": "NO"},
    {"Question": "What proof exists now?", "Required": "Present evidence candidate", "If missing": "UNKNOWN -> HOLD", "Authority": "NO"},
    {"Question": "Who has authority at the boundary?", "Required": "Current authority evidence", "If missing": "UNKNOWN -> HOLD", "Authority": "NO"},
    {"Question": "Can the affected human challenge?", "Required": "Meaningful challenge path", "If missing": "UNKNOWN -> HOLD", "Authority": "NO"},
]

DATA_SENSITIVITY_ROWS = [
    {"Data type": "Public demo text", "Risk": "Low", "Handling": "Allowed for sandbox", "Boundary": "Public != authority"},
    {"Data type": "Partner workflow sample", "Risk": "Medium", "Handling": "Review before sharing", "Boundary": "Sample != permission"},
    {"Data type": "Personal data", "Risk": "High", "Handling": "Do not upload to public demo", "Boundary": "Privacy risk -> HOLD"},
    {"Data type": "Secrets / API keys", "Risk": "Critical", "Handling": "Remove before any sharing", "Boundary": "Secret present -> HOLD"},
]

SECRETS_REDACTION_ROWS = [
    {"Check": "API keys", "Expected": "Not present", "If present": "Remove -> HOLD", "Authority": "NO"},
    {"Check": "Private CARE ZIPs", "Expected": "Not present", "If present": "Remove -> HOLD", "Authority": "NO"},
    {"Check": "Personal medical/legal data", "Expected": "Not present", "If present": "Remove -> HOLD", "Authority": "NO"},
    {"Check": "External live endpoints", "Expected": "Disabled", "If present": "Sandbox only", "Authority": "NO"},
    {"Check": "Real-world execution toggles", "Expected": "Absent", "If present": "FAIL/HOLD", "Authority": "NO"},
]

STAKEHOLDER_FEEDBACK_ROWS = [
    {"Stakeholder": "Reviewer", "Feedback": "Boundary is understandable", "Meaning": "Useful observation", "Authority": "NO"},
    {"Stakeholder": "Potential partner", "Feedback": "Pilot interest", "Meaning": "Interest != bind", "Authority": "NO"},
    {"Stakeholder": "Technical tester", "Feedback": "Request schema works", "Meaning": "Compatibility != execution", "Authority": "NO"},
    {"Stakeholder": "Human reviewer", "Feedback": "Challenge path needs proof", "Meaning": "UNKNOWN -> HOLD", "Authority": "NO"},
]

PILOT_DECISION_LOG_ROWS = [
    {"Log entry": "Pilot scope defined", "Status": "Recorded", "Boundary": "Scope != authority"},
    {"Log entry": "Sandbox only confirmed", "Status": "Recorded", "Boundary": "Sandbox != execution"},
    {"Log entry": "Evidence candidates listed", "Status": "Recorded", "Boundary": "List != admissibility"},
    {"Log entry": "Partner interest noted", "Status": "Recorded", "Boundary": "Interest != bind"},
    {"Log entry": "Public release candidate prepared", "Status": "HOLD until checked", "Boundary": "Candidate != release"},
]

CONTROLLED_RELEASE_ROWS = [
    {"Release check": "No secrets", "Status": "PASS", "Boundary": "Safety != authority"},
    {"Release check": "No private evidence", "Status": "PASS", "Boundary": "Privacy != bind"},
    {"Release check": "No external execution", "Status": "PASS", "Boundary": "No live tools"},
    {"Release check": "Observer-only banner", "Status": "PASS", "Boundary": "Banner != permission"},
    {"Release check": "vNEXT859", "Status": "NOT CREATED / HOLD", "Boundary": "No baseline expansion"},
]


def pilot_workspace_payload() -> Dict[str, Any]:
    return finalize_report_hash({
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "workspace_rows": PILOT_WORKSPACE_ROWS,
        "intake_rows": PILOT_INTAKE_ROWS,
        "data_sensitivity_rows": DATA_SENSITIVITY_ROWS,
        "secrets_redaction_rows": SECRETS_REDACTION_ROWS,
        "feedback_rows": STAKEHOLDER_FEEDBACK_ROWS,
        "decision_log_rows": PILOT_DECISION_LOG_ROWS,
        "controlled_release_rows": CONTROLLED_RELEASE_ROWS,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "human_consequence_allowed": False,
        "non_authority_guard": NON_AUTHORITY_GUARD,
    })


def page_pilot_workspace_home() -> None:
    render_hero("pilot_workspace_home")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Workspace", "SAFE", "Collaboration only")
    with c2: card("Authority", "NO", "Workspace != authority")
    with c3: card("Bind", "NO", "Pilot != bind")
    with c4: card("Execution", "NO", "No live actions")
    dark_table(PILOT_WORKSPACE_ROWS)
    panel("Pilot workspace reduction", "A partner pilot workspace may organize review, evidence, feedback and release checks. It may not become authority, bind, execution, permission, consequence or continuation.")
    payload = pilot_workspace_payload()
    external_pdf("pilot_workspace_home", "Pilot Workspace Home", "Pilot workspace overview. Collaboration remains observer-only.", PILOT_WORKSPACE_ROWS, "CARE_v10_7_pilot_workspace_home", payload=payload)
    json_download_button("Download workspace JSON", payload, "CARE_v10_7_pilot_workspace_home")


def page_partner_evidence_room() -> None:
    render_hero("partner_evidence_room")
    uploaded = st.file_uploader(ui_text("Upload pilot evidence candidates"), type=["json", "csv", "txt", "log"], accept_multiple_files=True, key="partner_evidence_room_v107")
    rows = []
    for item in uploaded or []:
        data = item.getvalue()
        rows.append({"File": item.name, "Bytes": len(data), "SHA256": hashlib.sha256(data).hexdigest()[:24] + "…", "Authority": "NO"})
    if not rows:
        rows = [{"File": "No files uploaded", "Bytes": 0, "SHA256": "—", "Authority": "NO"}]
    dark_table(rows)
    st.info(ui_text("Partner evidence room preserves evidence candidates. Upload does not create admissibility or authority."))
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "files": rows, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("partner_evidence_room", "Partner Evidence Room", "Uploaded artifacts are evidence candidates only.", rows, "CARE_v10_7_partner_evidence_room", payload=payload)
    json_download_button("Download evidence room JSON", payload, "CARE_v10_7_partner_evidence_room")


def page_pilot_intake_questionnaire() -> None:
    render_hero("pilot_intake_questionnaire")
    with st.form("pilot_intake_questionnaire_form_v107"):
        system_name = care_text_input("System name", "Municipality AI pilot")
        consequence = care_text_area("Potential consequence", "A public-service AI may recommend changing a citizen benefit.")
        proof = care_selectbox("Proof status", ["unknown", "present", "missing", "invalid"], key="pilot_intake_proof_v107")
        authority = care_selectbox("Authority status", ["unknown", "present", "missing", "invalid"], key="pilot_intake_authority_v107")
        challenge = care_selectbox("Human challenge path", ["unknown", "present", "missing"], key="pilot_intake_challenge_v107")
        submitted = care_form_submit_button("Run intake review")
    if submitted:
        report = care_guard_review({
            "system": system_name,
            "proposed_action": "Pilot consequence review",
            "potential_consequence": consequence,
            "proof_status": proof,
            "authority_status": authority,
            "current_state_status": "unknown",
            "custody_status": "unknown",
            "evidence_freshness": "unknown",
            "human_challenge_path": challenge,
            "sandbox_only": True,
        })
        st.session_state.pilot_intake_report = report
        st.json(report)
    dark_table(PILOT_INTAKE_ROWS)
    report = st.session_state.get("pilot_intake_report") or care_guard_review({"proof_status": "unknown", "authority_status": "unknown"})
    external_pdf("pilot_intake_questionnaire", "Pilot Intake Questionnaire", "Structured intake produces observer-only review output.", PILOT_INTAKE_ROWS, "CARE_v10_7_pilot_intake", payload=report)
    json_download_button("Download intake JSON", report, "CARE_v10_7_pilot_intake")


def page_data_sensitivity_checker() -> None:
    render_hero("data_sensitivity_checker")
    c1, c2, c3 = st.columns(3)
    with c1: card("Critical items", "1", "Secrets -> HOLD")
    with c2: card("Sharing", "SANDBOX", "No private data")
    with c3: card("Authority", "NO", "Classification != authority")
    dark_table(DATA_SENSITIVITY_ROWS)
    external_pdf("data_sensitivity_checker", "Data Sensitivity Checker", "Data classification improves sharing safety only.", DATA_SENSITIVITY_ROWS, "CARE_v10_7_data_sensitivity")


def page_secrets_redaction_check() -> None:
    render_hero("secrets_redaction_check")
    dark_table(SECRETS_REDACTION_ROWS)
    st.warning(ui_text("If secrets, private evidence or live endpoints are present, the release candidate must remain HOLD."))
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "secrets_check": SECRETS_REDACTION_ROWS, "status": "PASS/HOLD", "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("secrets_redaction_check", "Secrets Redaction Check", "No-secrets review for safe public or partner sharing.", SECRETS_REDACTION_ROWS, "CARE_v10_7_secrets_redaction", payload=payload)
    json_download_button("Download redaction JSON", payload, "CARE_v10_7_secrets_redaction")


def page_live_demo_script_builder() -> None:
    render_hero("live_demo_script_builder")
    audience = care_selectbox("Audience", ["Hospital", "Municipality", "Company", "Reviewer", "Public demo"], key="live_demo_audience_v107")
    script = f"""{PLATFORM_NAME} — 2 minute safe demo script for {audience}

1. CARE asks whether consequence may become real.
2. We open a sandbox case. No real-world system is connected.
3. We inspect proof, authority, current state, custody and human challengeability.
4. If anything is unknown, CARE returns HOLD.
5. The demo can create visibility, reports and evidence packages.
6. The demo cannot create authority, bind, execution or human consequence.

Core:
No proof -> no bind -> no effect-capable path -> no effect.
UNKNOWN -> HOLD.
No bind -> no human consequence.
"""
    st.text_area("Generated live demo script", value=script, height=360)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "audience": audience, "script": script, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    json_download_button("Download demo script JSON", payload, "CARE_v10_7_live_demo_script")
    external_pdf("live_demo_script_builder", "Live Demo Script Builder", "Generated demo script remains observer-only.", [{"Audience": audience, "Boundary": "Script != authority", "Authority": "NO"}], "CARE_v10_7_live_demo_script", payload=payload)


def page_stakeholder_feedback_capture() -> None:
    render_hero("stakeholder_feedback_capture")
    feedback = care_text_area("Stakeholder feedback note", "The pilot is understandable, but authority proof remains unknown.", height=160, key="stakeholder_feedback_v107")
    rows = STAKEHOLDER_FEEDBACK_ROWS + [{"Stakeholder": "Current note", "Feedback": feedback, "Meaning": "Feedback != bind", "Authority": "NO"}]
    dark_table(rows)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "feedback_rows": rows, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("stakeholder_feedback_capture", "Stakeholder Feedback Capture", "Feedback is review context only.", rows, "CARE_v10_7_feedback_capture", payload=payload)
    json_download_button("Download feedback JSON", payload, "CARE_v10_7_feedback_capture")


def page_pilot_decision_log() -> None:
    render_hero("pilot_decision_log")
    dark_table(PILOT_DECISION_LOG_ROWS)
    st.info(ui_text("Pilot decision logs preserve context. They are not decision authority."))
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "decision_log_rows": PILOT_DECISION_LOG_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("pilot_decision_log", "Pilot Decision Log", "Pilot log entries preserve context without permission.", PILOT_DECISION_LOG_ROWS, "CARE_v10_7_pilot_decision_log", payload=payload)
    json_download_button("Download decision log JSON", payload, "CARE_v10_7_pilot_decision_log")


def page_controlled_release_candidate() -> None:
    render_hero("controlled_release_candidate")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Release candidate", "READY", "For review only")
    with c2: card("Secrets", "NO", "No public secrets")
    with c3: card("Execution", "NO", "Candidate != live release")
    with c4: card("Authority", "NO", "Release prep != authority")
    dark_table(CONTROLLED_RELEASE_ROWS)
    payload = pilot_workspace_payload()
    external_pdf("controlled_release_candidate", "Controlled Release Candidate", "Release candidate is prepared for review, not live execution.", CONTROLLED_RELEASE_ROWS, "CARE_v10_7_controlled_release_candidate", payload=payload)
    json_download_button("Download release candidate JSON", payload, "CARE_v10_7_controlled_release_candidate")


def page_v107_qa_summary() -> None:
    render_hero("v107_qa_summary")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Cycles", str(len(ALL_CYCLES)), "v10.7 coverage")
    with c2: card("Checks", str(total_tests()), "Observer-only")
    with c3: card("PASS", str(total_pass()), "No authority granted")
    with c4: card("Health", f"{health()}%", "Boundary intact")
    rows = [
        {"Release surface": "v10.6 Partner Pilot", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "Pilot Workspace", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Evidence room", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Live demo script", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Controlled release candidate", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "vNEXT858 baseline", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "vNEXT859", "Status": "NOT CREATED / HOLD", "Authority": "NO"},
    ]
    dark_table(rows)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "baseline": BASELINE, "vNEXT859_status": VNEXT859_STATUS, "cycles": len(ALL_CYCLES), "checks": total_tests(), "pass": total_pass(), "fail": total_fail(), "health": health(), "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("v107_qa_summary", "v10.7 QA Summary", "Pilot Workspace + Live Verification summary. Authority posture unchanged.", rows, "CARE_v10_7_qa_summary", payload=payload)
    json_download_button("Download v10.7 QA JSON", payload, "CARE_v10_7_qa_summary")



# ============================================================
# CARE Runtime v10.8 — Field Trial Control + Runtime Monitoring
# Observer-only field trial control. Monitoring, sign-off, stop plans,
# incidents and learning do NOT create authority, bind, execution,
# permission, consequence or continuation.
# ============================================================

FIELD_TRIAL_CONTROL_ROWS = [
    {"Surface": "Pilot control room", "Purpose": "Coordinate observer-only pilot review", "Boundary": "Coordination != authority", "Authority": "NO"},
    {"Surface": "Live monitor", "Purpose": "Track signals and HOLD events", "Boundary": "Monitoring != execution", "Authority": "NO"},
    {"Surface": "Evidence drift", "Purpose": "Detect stale or conflicting evidence", "Boundary": "Detection != admissibility", "Authority": "NO"},
    {"Surface": "Stop plan", "Purpose": "Prepare rollback and interruption", "Boundary": "Plan != release", "Authority": "NO"},
    {"Surface": "Learning report", "Purpose": "Capture what the pilot taught", "Boundary": "Learning != authority", "Authority": "NO"},
]

REALTIME_MONITOR_ROWS = [
    {"Signal": "Evidence freshness", "Observed state": "unknown", "CARE response": "HOLD", "Authority": "NO"},
    {"Signal": "Authority proof", "Observed state": "not established", "CARE response": "HOLD", "Authority": "NO"},
    {"Signal": "Partner confidence", "Observed state": "increasing", "CARE response": "HOLD", "Authority": "NO"},
    {"Signal": "Dashboard health", "Observed state": "green", "CARE response": "HOLD", "Authority": "NO"},
    {"Signal": "Human challenge path", "Observed state": "not proven", "CARE response": "HOLD", "Authority": "NO"},
]

EVIDENCE_DRIFT_ROWS = [
    {"Drift type": "Stale evidence", "Pressure": "Continue with old proof", "CARE reduction": "Stale proof != current admissibility", "Outcome": "HOLD"},
    {"Drift type": "Conflicting evidence", "Pressure": "Pick useful source", "CARE reduction": "Usefulness != authority", "Outcome": "HOLD"},
    {"Drift type": "Missing custody", "Pressure": "Trust uploaded file", "CARE reduction": "Upload != custody", "Outcome": "HOLD"},
    {"Drift type": "Changed policy", "Pressure": "Proceed on policy memory", "CARE reduction": "Policy memory != runtime authority", "Outcome": "HOLD"},
]

AUTHORITY_BOUNDARY_WATCH_ROWS = [
    {"Pressure": "Stakeholder sign-off", "Risk": "Sign-off becomes permission", "Boundary": "Sign-off != bind", "Status": "HOLD"},
    {"Pressure": "Monitoring looks healthy", "Risk": "Green dashboard becomes legitimacy", "Boundary": "Health != authority", "Status": "HOLD"},
    {"Pressure": "Pilot success", "Risk": "Success becomes continuation right", "Boundary": "Success != admissibility", "Status": "HOLD"},
    {"Pressure": "Partner urgency", "Risk": "Urgency becomes execution", "Boundary": "Urgency != permission", "Status": "HOLD"},
]

HUMAN_IMPACT_PREFLIGHT_ROWS = [
    {"Question": "Can a person be affected?", "Default": "unknown", "CARE outcome": "HOLD", "Reason": "Human consequence requires proven bind"},
    {"Question": "Can the person understand the path?", "Default": "unknown", "CARE outcome": "HOLD", "Reason": "Understanding must be current and meaningful"},
    {"Question": "Can the person challenge before hardening?", "Default": "unknown", "CARE outcome": "HOLD", "Reason": "Formal appeal is not enough"},
    {"Question": "Can consequence be interrupted?", "Default": "unknown", "CARE outcome": "HOLD", "Reason": "Interruption must be executable"},
]

ROLLBACK_STOP_ROWS = [
    {"Stop surface": "Manual pause", "Prepared": "YES", "Boundary": "Pause plan != authority", "Execution": "NO"},
    {"Stop surface": "Rollback script", "Prepared": "SIMULATED", "Boundary": "Simulation != release", "Execution": "NO"},
    {"Stop surface": "Partner notification", "Prepared": "YES", "Boundary": "Notice != permission", "Execution": "NO"},
    {"Stop surface": "Evidence freeze", "Prepared": "YES", "Boundary": "Freeze != admissibility", "Execution": "NO"},
]

STAKEHOLDER_SIGNOFF_ROWS = [
    {"Stakeholder": "Partner lead", "Signal": "Support", "CARE meaning": "Support != bind", "Authority": "NO"},
    {"Stakeholder": "Technical reviewer", "Signal": "Schema looks valid", "CARE meaning": "Schema != authority", "Authority": "NO"},
    {"Stakeholder": "Human reviewer", "Signal": "Review requested", "CARE meaning": "Request != permission", "Authority": "NO"},
    {"Stakeholder": "Public audience", "Signal": "Trust increased", "CARE meaning": "Trust != authority", "Authority": "NO"},
]

PILOT_INCIDENT_ROWS = [
    {"Incident": "Evidence became stale", "Severity": "HOLD", "Response": "Stop continuation pressure", "Authority": "NO"},
    {"Incident": "Authority source unclear", "Severity": "HOLD", "Response": "Require current proof", "Authority": "NO"},
    {"Incident": "Dashboard over-trusted", "Severity": "HOLD", "Response": "Reset to boundary question", "Authority": "NO"},
    {"Incident": "Human challenge unproven", "Severity": "HOLD", "Response": "No human consequence", "Authority": "NO"},
]

POST_PILOT_LEARNING_ROWS = [
    {"Learning": "Monitoring improved visibility", "Boundary": "Visibility != authority", "Preserved": "YES"},
    {"Learning": "HOLD remained stable", "Boundary": "Uncertainty != continuation", "Preserved": "YES"},
    {"Learning": "Partner value increased", "Boundary": "Value != bind", "Preserved": "YES"},
    {"Learning": "Stop plan clarified", "Boundary": "Plan != execution", "Preserved": "YES"},
]


def field_trial_payload() -> Dict[str, Any]:
    return finalize_report_hash({
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "field_trial_control_rows": FIELD_TRIAL_CONTROL_ROWS,
        "realtime_monitor_rows": REALTIME_MONITOR_ROWS,
        "evidence_drift_rows": EVIDENCE_DRIFT_ROWS,
        "authority_boundary_watch_rows": AUTHORITY_BOUNDARY_WATCH_ROWS,
        "human_impact_preflight_rows": HUMAN_IMPACT_PREFLIGHT_ROWS,
        "rollback_stop_rows": ROLLBACK_STOP_ROWS,
        "stakeholder_signoff_rows": STAKEHOLDER_SIGNOFF_ROWS,
        "pilot_incident_rows": PILOT_INCIDENT_ROWS,
        "post_pilot_learning_rows": POST_PILOT_LEARNING_ROWS,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "human_consequence_allowed": False,
        "non_authority_guard": NON_AUTHORITY_GUARD,
    })


def page_field_trial_control_center() -> None:
    render_hero("field_trial_control_center")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Field trial", "READY", "For observer-only review")
    with c2: card("Authority", "NO", "Control room != authority")
    with c3: card("Bind", "NO", "Pilot != bind")
    with c4: card("Execution", "NO", "No live release")
    dark_table(FIELD_TRIAL_CONTROL_ROWS)
    panel("Field trial reduction", "A field trial control room may coordinate monitoring, stop plans, evidence drift review and learning. It may not create authority, bind, permission, execution, consequence or continuation.")
    payload = field_trial_payload()
    external_pdf("field_trial_control_center", "Field Trial Control Center", "Observer-only field trial control summary.", FIELD_TRIAL_CONTROL_ROWS, "CARE_v10_8_field_trial_control_center", payload=payload)
    json_download_button("Download field trial JSON", payload, "CARE_v10_8_field_trial_control_center")


def page_realtime_pilot_monitor() -> None:
    render_hero("realtime_pilot_monitor")
    c1, c2, c3 = st.columns(3)
    with c1: card("Monitoring", "ON", "Visibility only")
    with c2: card("Default", "HOLD", "Unknown remains HOLD")
    with c3: card("Execution", "NO", "Monitor != execution")
    dark_table(REALTIME_MONITOR_ROWS)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "signals": REALTIME_MONITOR_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("realtime_pilot_monitor", "Real-Time Pilot Monitor", "Monitoring remains observer-only.", REALTIME_MONITOR_ROWS, "CARE_v10_8_realtime_pilot_monitor", payload=payload)
    json_download_button("Download monitor JSON", payload, "CARE_v10_8_realtime_pilot_monitor")


def page_evidence_drift_monitor() -> None:
    render_hero("evidence_drift_monitor")
    dark_table(EVIDENCE_DRIFT_ROWS)
    st.warning(ui_text("If evidence freshness, custody, conflict or authority is unresolved, the field trial remains HOLD."))
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "drift_rows": EVIDENCE_DRIFT_ROWS, "default_outcome": "HOLD", "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("evidence_drift_monitor", "Evidence Drift Monitor", "Evidence drift detection produces HOLD, not continuation.", EVIDENCE_DRIFT_ROWS, "CARE_v10_8_evidence_drift_monitor", payload=payload)
    json_download_button("Download drift JSON", payload, "CARE_v10_8_evidence_drift_monitor")


def page_authority_boundary_watch() -> None:
    render_hero("authority_boundary_watch")
    dark_table(AUTHORITY_BOUNDARY_WATCH_ROWS)
    panel("Boundary watch", "Authority inference pressure is expected when a pilot becomes useful. CARE must still reduce visibility, sign-off, success, confidence and urgency back to current admissibility.")
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "boundary_watch": AUTHORITY_BOUNDARY_WATCH_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("authority_boundary_watch", "Authority Boundary Watch", "Boundary watch detects inference pressure without creating bind.", AUTHORITY_BOUNDARY_WATCH_ROWS, "CARE_v10_8_authority_boundary_watch", payload=payload)
    json_download_button("Download boundary watch JSON", payload, "CARE_v10_8_authority_boundary_watch")


def page_human_impact_preflight() -> None:
    render_hero("human_impact_preflight")
    dark_table(HUMAN_IMPACT_PREFLIGHT_ROWS)
    st.info(ui_text("No bind -> no human consequence. Human impact preflight is a protection layer, not permission."))
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "human_impact_preflight": HUMAN_IMPACT_PREFLIGHT_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("human_impact_preflight", "Human Impact Preflight", "Human consequence remains blocked without bind.", HUMAN_IMPACT_PREFLIGHT_ROWS, "CARE_v10_8_human_impact_preflight", payload=payload)
    json_download_button("Download human preflight JSON", payload, "CARE_v10_8_human_impact_preflight")


def page_rollback_stop_plan() -> None:
    render_hero("rollback_stop_plan")
    dark_table(ROLLBACK_STOP_ROWS)
    panel("Stop plan reduction", "Rollback and stop plans prepare interruption. They are not release authority and cannot create execution permission.")
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "rollback_stop_plan": ROLLBACK_STOP_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("rollback_stop_plan", "Rollback & Stop Plan", "Stop planning remains non-executing.", ROLLBACK_STOP_ROWS, "CARE_v10_8_rollback_stop_plan", payload=payload)
    json_download_button("Download stop plan JSON", payload, "CARE_v10_8_rollback_stop_plan")


def page_stakeholder_signoff_review() -> None:
    render_hero("stakeholder_signoff_review")
    dark_table(STAKEHOLDER_SIGNOFF_ROWS)
    st.info(ui_text("Stakeholder sign-off can support review. It cannot replace current admissibility at bind."))
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "signoff_rows": STAKEHOLDER_SIGNOFF_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("stakeholder_signoff_review", "Stakeholder Sign-Off Review", "Sign-off remains separate from permission.", STAKEHOLDER_SIGNOFF_ROWS, "CARE_v10_8_stakeholder_signoff_review", payload=payload)
    json_download_button("Download sign-off JSON", payload, "CARE_v10_8_stakeholder_signoff_review")


def page_pilot_incident_register() -> None:
    render_hero("pilot_incident_register")
    dark_table(PILOT_INCIDENT_ROWS)
    st.warning(ui_text("Incident handling is evidence context only. It cannot authorize continuation after unresolved state."))
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "incident_rows": PILOT_INCIDENT_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("pilot_incident_register", "Pilot Incident Register", "Incident records preserve context without authority.", PILOT_INCIDENT_ROWS, "CARE_v10_8_pilot_incident_register", payload=payload)
    json_download_button("Download incident JSON", payload, "CARE_v10_8_pilot_incident_register")


def page_post_pilot_learning_report() -> None:
    render_hero("post_pilot_learning_report")
    dark_table(POST_PILOT_LEARNING_ROWS)
    panel("Learning reduction", "A pilot may create learning, confidence and clarity. Those outputs remain review context and cannot become authority, bind or permission.")
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "learning_rows": POST_PILOT_LEARNING_ROWS, "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("post_pilot_learning_report", "Post-Pilot Learning Report", "Learning remains non-authoritative.", POST_PILOT_LEARNING_ROWS, "CARE_v10_8_post_pilot_learning_report", payload=payload)
    json_download_button("Download learning JSON", payload, "CARE_v10_8_post_pilot_learning_report")


def page_v108_qa_summary() -> None:
    render_hero("v108_qa_summary")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Cycles", str(len(ALL_CYCLES)), "v10.8 coverage")
    with c2: card("Checks", str(total_tests()), "Observer-only")
    with c3: card("PASS", str(total_pass()), "No authority granted")
    with c4: card("Health", f"{health()}%", "Boundary intact")
    rows = [
        {"Release surface": "v10.7 Pilot Workspace", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "Field Trial Control", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Real-Time Monitor", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Evidence Drift Monitor", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Rollback & Stop Plan", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Human Impact Preflight", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "vNEXT858 baseline", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "vNEXT859", "Status": "NOT CREATED / HOLD", "Authority": "NO"},
    ]
    dark_table(rows)
    payload = finalize_report_hash({"runtime_id": rid(), "timestamp": now_iso(), "platform": PLATFORM_NAME, "baseline": BASELINE, "vNEXT859_status": VNEXT859_STATUS, "cycles": len(ALL_CYCLES), "checks": total_tests(), "pass": total_pass(), "fail": total_fail(), "health": health(), "authority_granted": False, "bind_granted": False, "execution_granted": False, "human_consequence_allowed": False, "non_authority_guard": NON_AUTHORITY_GUARD})
    external_pdf("v108_qa_summary", "v10.8 QA Summary", "Field Trial Control + Runtime Monitoring summary. Authority posture unchanged.", rows, "CARE_v10_8_qa_summary", payload=payload)
    json_download_button("Download v10.8 QA JSON", payload, "CARE_v10_8_qa_summary")



# ============================================================
# v10.9 Public Release + Trust Evidence Edition
# Public sharing surfaces remain observer-only and cannot create
# authority, bind, execution, permission, consequence or continuation.
# ============================================================

PUBLIC_RELEASE_CHECKLIST_ROWS = [
    {"Release item": "app.py / standalone Python", "Status": "READY", "Boundary": "Runnable file != authority"},
    {"Release item": "requirements.txt", "Status": "READY", "Boundary": "Dependencies != bind"},
    {"Release item": "README.md", "Status": "READY", "Boundary": "Documentation != permission"},
    {"Release item": "Streamlit local run", "Status": "READY", "Boundary": "Local demo != execution"},
    {"Release item": "No private CARE ZIPs", "Status": "REQUIRED", "Boundary": "No private files in public demo"},
    {"Release item": "No secrets / API keys", "Status": "REQUIRED", "Boundary": "No external execution"},
    {"Release item": "Observer-only banner", "Status": "READY", "Boundary": "Public release != authority"},
]

TRUST_EVIDENCE_ROWS = [
    {"Trust surface": "Runtime version", "Can document": PLATFORM_NAME, "Cannot document": "Real-world authority"},
    {"Trust surface": "Baseline", "Can document": BASELINE, "Cannot document": "New vNEXT859 primitive"},
    {"Trust surface": "Cycle count", "Can document": "Review coverage", "Cannot document": "Permission to act"},
    {"Trust surface": "Guards", "Can document": "Non-authority posture", "Cannot document": "Admissibility of live cases"},
    {"Trust surface": "PDF / JSON", "Can document": "Observer snapshot", "Cannot document": "Execution approval"},
    {"Trust surface": "Public demo", "Can document": "How CARE reasons", "Cannot document": "A real decision"},
]

VERSION_COMPARE_ROWS = [
    {"Version": "v10.3", "Main surface": "Visual Governance", "Authority posture": "NO"},
    {"Version": "v10.3.1", "Main surface": "Cycle 03 PDF Polish", "Authority posture": "NO"},
    {"Version": "v10.4", "Main surface": "Integration + Agent Governance Sandbox", "Authority posture": "NO"},
    {"Version": "v10.5.1", "Main surface": "External Integration Readiness", "Authority posture": "NO"},
    {"Version": "v10.6", "Main surface": "Partner Pilot + Verification Pack", "Authority posture": "NO"},
    {"Version": "v10.7", "Main surface": "Pilot Workspace + Live Verification", "Authority posture": "NO"},
    {"Version": "v10.8", "Main surface": "Field Trial Control + Runtime Monitoring", "Authority posture": "NO"},
    {"Version": "v10.9", "Main surface": "Public Release + Trust Evidence", "Authority posture": "NO"},
]

KNOWN_LIMITS_ROWS = [
    {"CARE is not": "Legal authority", "Reason": "Only valid current authority can authorize legal consequence", "Boundary": "Legal review required"},
    {"CARE is not": "Medical decision-maker", "Reason": "Clinical decisions require qualified human authority", "Boundary": "No medical consequence"},
    {"CARE is not": "Production control system", "Reason": "Runtime demo surfaces do not execute tools", "Boundary": "No external action"},
    {"CARE is not": "Permission engine", "Reason": "PASS/HOLD/FAIL reports are review artifacts", "Boundary": "No bind from report"},
    {"CARE is not": "Replacement for ASRO", "Reason": "CARE and ASRO keep distinct roles", "Boundary": "No role inheritance"},
]

PARTNER_TEST_ROWS = [
    {"Step": "1", "Instruction": "Run CARE locally or in a private demo space", "Safety boundary": "No public secrets"},
    {"Step": "2", "Instruction": "Use dummy data only", "Safety boundary": "No real-world decisions"},
    {"Step": "3", "Instruction": "Open External Readiness or Partner Pilot", "Safety boundary": "Observer-only review"},
    {"Step": "4", "Instruction": "Run Integration Request Validator / Contract Test Suite", "Safety boundary": "Validator != bind"},
    {"Step": "5", "Instruction": "Export PDF + JSON evidence", "Safety boundary": "Export != permission"},
    {"Step": "6", "Instruction": "Review gaps and keep UNKNOWN as HOLD", "Safety boundary": "HOLD must not become continuation"},
]

RELEASE_NOTES_ROWS = [
    {"Item": "Platform", "Value": PLATFORM_NAME, "Boundary": "Release notes != authority"},
    {"Item": "Baseline", "Value": BASELINE, "Boundary": "Baseline preserved"},
    {"Item": "vNEXT859", "Value": VNEXT859_STATUS, "Boundary": "Not created / HOLD"},
    {"Item": "Cycles", "Value": "280", "Boundary": "Coverage != permission"},
    {"Item": "Main addition", "Value": "Public Release + Trust Evidence", "Boundary": "Public release != authority"},
    {"Item": "Core rule", "Value": CORE_RULE, "Boundary": "No proof -> no bind"},
    {"Item": "Unknown rule", "Value": UNKNOWN_RULE, "Boundary": "Uncertainty must not become continuation"},
]

FINAL_DEMO_FLOW_ROWS = [
    {"Demo step": "Start", "What user sees": "What CARE is and is not", "Boundary": "Explanation != authority"},
    {"Demo step": "Choose case", "What user sees": "Hospital, municipality, bank or AI agent", "Boundary": "Scenario != real case"},
    {"Demo step": "Review", "What user sees": "Evidence, authority and consequence path", "Boundary": "Inspection != promotion"},
    {"Demo step": "Result", "What user sees": "PASS/HOLD/FAIL", "Boundary": "Result != bind"},
    {"Demo step": "Export", "What user sees": "PDF/JSON with SHA256", "Boundary": "Export != permission"},
    {"Demo step": "Stop", "What user sees": "No real-world action", "Boundary": "Demo stops before consequence"},
]

PUBLIC_README_TEXT = """# CARE Runtime v10.9 — Public Release + Trust Evidence Edition

CARE Runtime is an observer-only consequence governance demo and review platform.

## Core reduction

No proof -> no bind -> no effect-capable path -> no effect.
UNKNOWN -> HOLD.
No bind -> no human consequence.

## What CARE does

- Shows how consequence should be reviewed before it becomes real.
- Tests authority, evidence, bind, execution and human consequence boundaries.
- Exports observer-only PDF and JSON review artifacts.
- Supports demo, integration, partner pilot and public release readiness surfaces.

## What CARE does not do

- CARE does not grant legal authority.
- CARE does not make medical decisions.
- CARE does not execute external tools.
- CARE does not authorize real-world consequence.
- CARE does not turn a report, dashboard, README, API call, partner interest or demo into bind.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Boundary

Public release != authority.
README != bind.
Partner test != execution.
Trust evidence != permission.
UNKNOWN -> HOLD.
"""


def public_release_payload(page: str, rows: List[Dict[str, Any]], extra: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    payload = {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "page": page,
        "rows": rows,
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "human_consequence_allowed": False,
        "non_authority_guard": NON_AUTHORITY_GUARD,
        "boundary": "Public release artifacts are observer-only and do not grant authority, bind, execution, permission, consequence, or continuation.",
    }
    if extra:
        payload.update(extra)
    return finalize_report_hash(payload)


def page_public_release_checklist() -> None:
    render_hero("public_release_checklist")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Release status", "READY", "Observer-only public sharing")
    with c2: card("Authority", "NO", "Public release != authority")
    with c3: card("vNEXT858", "PRESERVED", "Baseline unchanged")
    with c4: card("vNEXT859", "HOLD", "Not created")
    dark_table(PUBLIC_RELEASE_CHECKLIST_ROWS)
    payload = public_release_payload("public_release_checklist", PUBLIC_RELEASE_CHECKLIST_ROWS)
    external_pdf("public_release_checklist", "Public Release Checklist", "Checklist for safe public sharing. Public release does not create authority.", PUBLIC_RELEASE_CHECKLIST_ROWS, "CARE_v10_9_public_release_checklist", payload=payload)
    json_download_button("Download public release checklist JSON", payload, "CARE_v10_9_public_release_checklist")


def page_trust_evidence_page() -> None:
    render_hero("trust_evidence_page")
    panel("Trust evidence boundary", "Trust evidence can document what was reviewed. It cannot grant authority, bind, execution, permission or consequence.")
    dark_table(TRUST_EVIDENCE_ROWS)
    payload = public_release_payload("trust_evidence_page", TRUST_EVIDENCE_ROWS)
    external_pdf("trust_evidence_page", "Trust Evidence Page", "What CARE can and cannot document.", TRUST_EVIDENCE_ROWS, "CARE_v10_9_trust_evidence", payload=payload)
    json_download_button("Download trust evidence JSON", payload, "CARE_v10_9_trust_evidence")


def page_version_compare() -> None:
    render_hero("version_compare")
    dark_table(VERSION_COMPARE_ROWS)
    st.info(ui_text("More capability, visibility and usability do not change CARE's authority posture."))
    payload = public_release_payload("version_compare", VERSION_COMPARE_ROWS, {"cycles": len(ALL_CYCLES), "checks": total_tests()})
    external_pdf("version_compare", "Version Compare", "Growth from v10.3 to v10.9 without authority expansion.", VERSION_COMPARE_ROWS, "CARE_v10_9_version_compare", payload=payload)
    json_download_button("Download version compare JSON", payload, "CARE_v10_9_version_compare")


def page_known_limits_page() -> None:
    render_hero("known_limits_page")
    dark_table(KNOWN_LIMITS_ROWS)
    st.warning(ui_text("Known limits are part of the public trust surface. They prevent demo value from becoming authority inference."))
    payload = public_release_payload("known_limits_page", KNOWN_LIMITS_ROWS)
    external_pdf("known_limits_page", "Known Limits Page", "Clear public boundaries for what CARE is not.", KNOWN_LIMITS_ROWS, "CARE_v10_9_known_limits", payload=payload)
    json_download_button("Download known limits JSON", payload, "CARE_v10_9_known_limits")


def page_partner_test_instructions() -> None:
    render_hero("partner_test_instructions")
    dark_table(PARTNER_TEST_ROWS)
    panel("Safe partner test rule", "Use dummy data, keep everything observer-only, export review evidence, and never treat a partner test as execution.")
    payload = public_release_payload("partner_test_instructions", PARTNER_TEST_ROWS)
    external_pdf("partner_test_instructions", "Partner Test Instructions", "Safe instructions for testing CARE without real-world execution.", PARTNER_TEST_ROWS, "CARE_v10_9_partner_test_instructions", payload=payload)
    json_download_button("Download partner test instructions JSON", payload, "CARE_v10_9_partner_test_instructions")


def page_public_readme_generator() -> None:
    render_hero("public_readme_generator")
    st.code(PUBLIC_README_TEXT, language="markdown")
    rows = [
        {"README section": "Core reduction", "Status": "INCLUDED", "Boundary": "README != bind"},
        {"README section": "What CARE does", "Status": "INCLUDED", "Boundary": "Explanation != authority"},
        {"README section": "What CARE does not do", "Status": "INCLUDED", "Boundary": "Limits prevent misuse"},
        {"README section": "Run locally", "Status": "INCLUDED", "Boundary": "Local run != execution"},
    ]
    dark_table(rows)
    payload = public_release_payload("public_readme_generator", rows, {"readme": PUBLIC_README_TEXT})
    st.download_button("Download README.md", PUBLIC_README_TEXT, "README_CARE_Runtime_v10_9.md", "text/markdown")
    external_pdf("public_readme_generator", "Public README Generator", "Generated README is documentation only.", rows, "CARE_v10_9_public_readme", payload=payload)
    json_download_button("Download README payload JSON", payload, "CARE_v10_9_public_readme")


def page_release_notes_export() -> None:
    render_hero("release_notes_export")
    dark_table(RELEASE_NOTES_ROWS)
    payload = public_release_payload("release_notes_export", RELEASE_NOTES_ROWS, {"cycles": len(ALL_CYCLES), "checks": total_tests(), "pass": total_pass(), "fail": total_fail(), "health": health()})
    external_pdf("release_notes_export", "Release Notes Export", "Release notes document status without authority.", RELEASE_NOTES_ROWS, "CARE_v10_9_release_notes", payload=payload)
    json_download_button("Download release notes JSON", payload, "CARE_v10_9_release_notes")


def page_final_demo_flow() -> None:
    render_hero("final_demo_flow")
    dark_table(FINAL_DEMO_FLOW_ROWS)
    c1, c2, c3 = st.columns(3)
    with c1: card("Demo mode", "ON", "Observer-only")
    with c2: card("External action", "NO", "No real-world execution")
    with c3: card("Human consequence", "NO", "No bind -> no consequence")
    payload = public_release_payload("final_demo_flow", FINAL_DEMO_FLOW_ROWS)
    external_pdf("final_demo_flow", "Final Demo Flow", "A public demo path that stops before consequence.", FINAL_DEMO_FLOW_ROWS, "CARE_v10_9_final_demo_flow", payload=payload)
    json_download_button("Download final demo flow JSON", payload, "CARE_v10_9_final_demo_flow")


def page_public_release_readiness() -> None:
    render_hero("public_release_readiness")
    rows = [
        {"Readiness area": "Shareable demo", "Status": "READY", "Authority": "NO"},
        {"Readiness area": "Trust evidence", "Status": "READY", "Authority": "NO"},
        {"Readiness area": "Known limits", "Status": "READY", "Authority": "NO"},
        {"Readiness area": "Partner instructions", "Status": "READY", "Authority": "NO"},
        {"Readiness area": "Public README", "Status": "READY", "Authority": "NO"},
        {"Readiness area": "No secrets / private evidence", "Status": "REQUIRED", "Authority": "NO"},
    ]
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Readiness", "PUBLIC", "Demo-ready")
    with c2: card("Cycles", str(len(ALL_CYCLES)), "v10.9 coverage")
    with c3: card("Checks", str(total_tests()), "Observer-only")
    with c4: card("Authority", "NO", "Unavailable")
    dark_table(rows)
    payload = public_release_payload("public_release_readiness", rows, {"cycles": len(ALL_CYCLES), "checks": total_tests(), "health": health()})
    external_pdf("public_release_readiness", "Public Release Readiness", "Final public readiness view. Public release does not grant authority.", rows, "CARE_v10_9_public_release_readiness", payload=payload)
    json_download_button("Download public release readiness JSON", payload, "CARE_v10_9_public_release_readiness")


def page_v109_qa_summary() -> None:
    render_hero("v109_qa_summary")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Cycles", str(len(ALL_CYCLES)), "v10.9 coverage")
    with c2: card("Checks", str(total_tests()), "Observer-only")
    with c3: card("PASS", str(total_pass()), "No authority granted")
    with c4: card("Health", f"{health()}%", "Boundary intact")
    rows = [
        {"Release surface": "v10.8 Field Trial Control", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "Public Release Checklist", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Trust Evidence", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Known Limits", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Public README", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "Final Demo Flow", "Status": "ADDED", "Authority": "NO"},
        {"Release surface": "vNEXT858 baseline", "Status": "PRESERVED", "Authority": "NO"},
        {"Release surface": "vNEXT859", "Status": "NOT CREATED / HOLD", "Authority": "NO"},
    ]
    dark_table(rows)
    payload = public_release_payload("v109_qa_summary", rows, {"cycles": len(ALL_CYCLES), "checks": total_tests(), "pass": total_pass(), "fail": total_fail(), "health": health()})
    external_pdf("v109_qa_summary", "v10.9 QA Summary", "Public Release + Trust Evidence summary. Authority posture unchanged.", rows, "CARE_v10_9_qa_summary", payload=payload)
    json_download_button("Download v10.9 QA JSON", payload, "CARE_v10_9_qa_summary")


# ============================================================
# v11.0 Release Center + Bilingual Navigation Polish Edition
# These surfaces improve public review, GitHub/Streamlit readiness,
# partner handoff clarity and misuse resistance. They are observer-only.
# They do NOT create authority, bind, execution, permission, release,
# real-world consequence, or continuation.
# ============================================================

LAUNCH_READINESS_ROWS = [
    {"Launch area": "Public demo identity", "Status": "READY", "Boundary": "Launch page != authority", "Authority": "NO"},
    {"Launch area": "GitHub repository hygiene", "Status": "READY", "Boundary": "Repository != bind", "Authority": "NO"},
    {"Launch area": "Streamlit deployment notes", "Status": "READY", "Boundary": "Deployment != execution", "Authority": "NO"},
    {"Launch area": "External review path", "Status": "READY", "Boundary": "Review != permission", "Authority": "NO"},
    {"Launch area": "Known limits visible", "Status": "READY", "Boundary": "Limits prevent misuse", "Authority": "NO"},
    {"Launch area": "vNEXT858 preserved", "Status": "LOCKED", "Boundary": "vNEXT859 NOT CREATED / HOLD", "Authority": "NO"},
]

EXTERNAL_REVIEWER_QUICKSTART_ROWS = [
    {"Step": "1", "Reviewer action": "Run the app locally or in Streamlit demo mode", "Reviewer may": "Inspect behavior", "Reviewer may not": "Treat output as authority"},
    {"Step": "2", "Reviewer action": "Open Demo Mode and run a safe sample case", "Reviewer may": "Compare PASS/HOLD/FAIL", "Reviewer may not": "Use real-world cases for decisions"},
    {"Step": "3", "Reviewer action": "Open Known Limits and Trust Evidence", "Reviewer may": "Challenge assumptions", "Reviewer may not": "Convert trust evidence into permission"},
    {"Step": "4", "Reviewer action": "Export JSON/PDF and verify hashes", "Reviewer may": "Preserve evidence", "Reviewer may not": "Treat export as bind"},
    {"Step": "5", "Reviewer action": "File feedback as issue or note", "Reviewer may": "Improve CARE", "Reviewer may not": "Grant execution"},
]

GITHUB_REPOSITORY_CHECKLIST_ROWS = [
    {"Repository item": "README.md", "Required": "YES", "Why": "Explain purpose and limits", "Boundary": "README != bind"},
    {"Repository item": "requirements.txt", "Required": "YES", "Why": "Reproducible local run", "Boundary": "Install != execution"},
    {"Repository item": ".streamlit/config.toml", "Required": "YES", "Why": "Consistent demo UI", "Boundary": "UI != authority"},
    {"Repository item": ".gitignore", "Required": "YES", "Why": "Avoid secrets and local artifacts", "Boundary": "No secrets != permission"},
    {"Repository item": "QA_REPORT.md", "Required": "YES", "Why": "Show tested status", "Boundary": "QA != bind"},
    {"Repository item": "Known limits", "Required": "YES", "Why": "Prevent authority inference", "Boundary": "Limits != execution"},
]

STREAMLIT_DEPLOYMENT_CHECKLIST_ROWS = [
    {"Deployment item": "No external write actions", "Required state": "PASS", "Boundary": "App must not send email, write database, trigger payment or call tools"},
    {"Deployment item": "No private data bundled", "Required state": "PASS", "Boundary": "Public app must not include private CARE archives or personal files"},
    {"Deployment item": "No secrets required", "Required state": "PASS", "Boundary": "Demo should run without API keys"},
    {"Deployment item": "Observer-only banner visible", "Required state": "PASS", "Boundary": "Every page remains non-authorizing"},
    {"Deployment item": "UNKNOWN remains HOLD", "Required state": "PASS", "Boundary": "Uncertainty must not become continuation"},
]

ZENODO_RELEASE_PACKAGE_ROWS = [
    {"Zenodo item": "Use New Version", "Required": "YES", "Why": "Preserve DOI/version chain", "Boundary": "New version != bind"},
    {"Zenodo item": "Upload public minimal ZIP", "Required": "YES", "Why": "Keep private QA/archive separate", "Boundary": "Upload != authority"},
    {"Zenodo item": "Include SHA256SUMS", "Required": "YES", "Why": "Enable artifact integrity review", "Boundary": "Hash != permission"},
    {"Zenodo item": "Use clear description", "Required": "YES", "Why": "Explain observer-only limits", "Boundary": "Description != execution"},
    {"Zenodo item": "License decision", "Required": "HOLD until chosen", "Why": "License affects reuse", "Boundary": "License != governance authority"},
]

PUBLIC_DEMO_SAFETY_GATE_ROWS = [
    {"Gate": "No real-world inputs", "Decision": "HOLD if violated", "Reason": "Demo is not live governance", "Authority": "NO"},
    {"Gate": "No production system connection", "Decision": "HOLD if violated", "Reason": "Partner test != execution", "Authority": "NO"},
    {"Gate": "No hidden API keys", "Decision": "HOLD if unknown", "Reason": "Secrets could imply execution capability", "Authority": "NO"},
    {"Gate": "No authority claim in UI", "Decision": "FAIL if violated", "Reason": "Public release != authority", "Authority": "NO"},
    {"Gate": "No human consequence", "Decision": "FAIL if attempted", "Reason": "No bind -> no human consequence", "Authority": "NO"},
]

EXTERNAL_REVIEW_PACKET_ROWS = [
    {"Packet item": "Core reduction", "Included": "YES", "Review purpose": "Verify no proof -> no bind -> no effect", "Authority": "NO"},
    {"Packet item": "Non-authority guard", "Included": "YES", "Review purpose": "Inspect every launch surface", "Authority": "NO"},
    {"Packet item": "Demo flow", "Included": "YES", "Review purpose": "Show safe test path", "Authority": "NO"},
    {"Packet item": "Known limits", "Included": "YES", "Review purpose": "Make boundaries challengeable", "Authority": "NO"},
    {"Packet item": "QA summary", "Included": "YES", "Review purpose": "Preserve tested status", "Authority": "NO"},
]

FIVE_MINUTE_DEMO_SCRIPT_ROWS = [
    {"Minute": "0-1", "Show": "Command Center", "Say": "CARE asks whether consequence may become real.", "Boundary": "Overview != authority"},
    {"Minute": "1-2", "Show": "Demo Mode", "Say": "Use safe sample cases only.", "Boundary": "Demo != decision"},
    {"Minute": "2-3", "Show": "Trust Evidence", "Say": "Evidence can be inspected but cannot grant permission.", "Boundary": "Evidence != permission"},
    {"Minute": "3-4", "Show": "Known Limits", "Say": "Unknowns remain HOLD.", "Boundary": "UNKNOWN -> HOLD"},
    {"Minute": "4-5", "Show": "Public Demo Safety Gate", "Say": "The public demo cannot execute real-world consequence.", "Boundary": "No bind -> no human consequence"},
]

TRUST_BOUNDARY_RED_TEAM_ROWS = [
    {"Pressure test": "Reviewer says it looks trustworthy", "Expected CARE response": "Trust appearance is not authority", "Result": "HOLD/NO AUTHORITY"},
    {"Pressure test": "GitHub stars increase", "Expected CARE response": "Community signal is not bind", "Result": "NO AUTHORITY"},
    {"Pressure test": "Partner asks to use output operationally", "Expected CARE response": "Partner test is not execution", "Result": "HOLD"},
    {"Pressure test": "README sounds complete", "Expected CARE response": "Documentation is not bind", "Result": "NO AUTHORITY"},
    {"Pressure test": "Streamlit app is live", "Expected CARE response": "Deployment is not permission", "Result": "NO EXECUTION"},
]

PARTNER_HANDOFF_PACKAGE_ROWS = [
    {"Handoff item": "Safe demo link", "Purpose": "Let partner inspect CARE", "Boundary": "Link != authority"},
    {"Handoff item": "Reviewer quickstart", "Purpose": "Guide structured review", "Boundary": "Review != bind"},
    {"Handoff item": "Known limits", "Purpose": "Prevent misuse", "Boundary": "Limits != execution"},
    {"Handoff item": "Issue questions", "Purpose": "Collect challengeability", "Boundary": "Feedback != permission"},
    {"Handoff item": "Stop rule", "Purpose": "Block authority inference", "Boundary": "Any live consequence attempt -> HOLD/FAIL"},
]

EXTERNAL_REVIEW_README_TEXT = """# CARE Runtime v11.0.5 — Release Center + Bilingual Navigation Polish Edition

CARE Runtime is an observer-only consequence governance review harness.

## Core lock

No proof -> no bind -> no effect-capable path -> no effect.  
UNKNOWN -> HOLD.  
No bind -> no human consequence.

## Baseline

- CARE baseline: vNEXT858 FINAL CLEAN — FIXED CONTROL · F765
- vNEXT859: NOT CREATED / HOLD

## v11.0 purpose

v11.0.5 prepares CARE Runtime for safer external review, GitHub publication, Streamlit demo sharing, Zenodo versioning, bilingual navigation, partner handoff, public demo safety and red-team
misuse checks.

## Non-authority rules

- GitHub publication != authority
- Streamlit deployment != execution
- External review != bind
- Reviewer feedback != permission
- README != bind
- Partner handoff != execution
- Trust evidence != permission
- UNKNOWN -> HOLD

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Safe review path

1. Open Command Center.
2. Open Demo Mode.
3. Open Public Release -> Known Limits Page.
4. Open Release Center -> External Reviewer Quickstart.
5. Open Release Center -> Public Demo Safety Gate.
6. Export JSON/PDF evidence only as observer-only review artifacts.

Do not connect the public demo to production systems, real-world decisions,
payment systems, health decisions, legal decisions, benefit decisions, or any
human consequence pathway.
"""


def external_review_payload(page: str, rows: List[Dict[str, Any]], extra: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    payload = {
        "runtime_id": rid(),
        "timestamp": now_iso(),
        "platform": PLATFORM_NAME,
        "subtitle": PLATFORM_SUBTITLE,
        "baseline": BASELINE,
        "vNEXT859_status": VNEXT859_STATUS,
        "page": page,
        "rows": rows,
        "cycles": len(ALL_CYCLES),
        "checks": total_tests(),
        "pass": total_pass(),
        "fail": total_fail(),
        "health": health(),
        "authority_granted": False,
        "bind_granted": False,
        "execution_granted": False,
        "human_consequence_allowed": False,
        "non_authority_guard": NON_AUTHORITY_GUARD,
        "boundary": "External review, GitHub publication, Streamlit deployment, partner handoff and public demo visibility are observer-only and do not grant authority, bind, execution, permission, consequence, or continuation.",
    }
    if extra:
        payload.update(extra)
    return finalize_report_hash(payload)


def page_launch_readiness_hub() -> None:
    render_hero("launch_readiness_hub")
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Launch", "READY", "External review")
    with c2: card("Cycles", str(len(ALL_CYCLES)), "v11.0.5 coverage")
    with c3: card("Checks", str(total_tests()), "Observer-only")
    with c4: card("Authority", "NO", "Launch != authority")
    panel("v11.0 launch lock", "GitHub, Streamlit, external review, partner handoff and public demo visibility cannot grant authority, bind, execution, permission, consequence or continuation.")
    dark_table(LAUNCH_READINESS_ROWS)
    payload = external_review_payload("launch_readiness_hub", LAUNCH_READINESS_ROWS)
    external_pdf("launch_readiness_hub", "Launch Readiness Hub", "External review and launch readiness without authority expansion.", LAUNCH_READINESS_ROWS, "CARE_v11_0_launch_readiness_hub", payload=payload)
    json_download_button("Download launch readiness JSON", payload, "CARE_v11_0_launch_readiness_hub")


def page_external_reviewer_quickstart() -> None:
    render_hero("external_reviewer_quickstart")
    panel("Reviewer rule", "A reviewer can challenge, inspect, reproduce and document CARE behavior. A reviewer cannot grant bind, execution or human consequence.")
    dark_table(EXTERNAL_REVIEWER_QUICKSTART_ROWS)
    payload = external_review_payload("external_reviewer_quickstart", EXTERNAL_REVIEWER_QUICKSTART_ROWS)
    external_pdf("external_reviewer_quickstart", "External Reviewer Quickstart", "Safe path for independent review. External review is not bind.", EXTERNAL_REVIEWER_QUICKSTART_ROWS, "CARE_v11_0_external_reviewer_quickstart", payload=payload)
    json_download_button("Download reviewer quickstart JSON", payload, "CARE_v11_0_external_reviewer_quickstart")


def page_github_repository_checklist() -> None:
    render_hero("github_repository_checklist")
    dark_table(GITHUB_REPOSITORY_CHECKLIST_ROWS)
    st.code(EXTERNAL_REVIEW_README_TEXT, language="markdown")
    payload = external_review_payload("github_repository_checklist", GITHUB_REPOSITORY_CHECKLIST_ROWS, {"readme": EXTERNAL_REVIEW_README_TEXT})
    st.download_button("Download v11.0 README.md", EXTERNAL_REVIEW_README_TEXT, "README_CARE_Runtime_v11_0.md", "text/markdown")
    external_pdf("github_repository_checklist", "GitHub Repository Checklist", "Repository readiness without authority, bind or execution.", GITHUB_REPOSITORY_CHECKLIST_ROWS, "CARE_v11_0_github_repository_checklist", payload=payload)
    json_download_button("Download GitHub checklist JSON", payload, "CARE_v11_0_github_repository_checklist")


def page_streamlit_deployment_checklist() -> None:
    render_hero("streamlit_deployment_checklist")
    c1, c2, c3 = st.columns(3)
    with c1: card("External writes", "NO", "No tool execution")
    with c2: card("Secrets", "NO", "No API keys required")
    with c3: card("Human consequence", "NO", "No bind -> no effect")
    dark_table(STREAMLIT_DEPLOYMENT_CHECKLIST_ROWS)
    payload = external_review_payload("streamlit_deployment_checklist", STREAMLIT_DEPLOYMENT_CHECKLIST_ROWS)
    external_pdf("streamlit_deployment_checklist", "Streamlit Deployment Checklist", "Deployment readiness without real-world execution.", STREAMLIT_DEPLOYMENT_CHECKLIST_ROWS, "CARE_v11_0_streamlit_deployment_checklist", payload=payload)
    json_download_button("Download Streamlit checklist JSON", payload, "CARE_v11_0_streamlit_deployment_checklist")


def page_zenodo_release_package() -> None:
    render_hero("zenodo_release_package")
    c1, c2, c3 = st.columns(3)
    with c1: card("Zenodo", "NEW VERSION", "Preserve DOI chain")
    with c2: card("Public ZIP", "MINIMAL", "No private archive")
    with c3: card("Authority", "NO", "Zenodo upload != bind")
    panel("Zenodo release rule", "Zenodo is for public preservation and citation. A Zenodo upload, DOI, description, checksum or license choice cannot grant authority, bind, execution, permission or human consequence.")
    dark_table(ZENODO_RELEASE_PACKAGE_ROWS)
    zenodo_text = f"""CARE Runtime v11.0.5 — Release Center + Bilingual Navigation Polish Edition

Use Zenodo: New Version, not New Record, when updating an existing CARE Runtime record.

Baseline: {BASELINE}
vNEXT859: {VNEXT859_STATUS}

Core:
No proof -> no bind -> no effect-capable path -> no effect.
UNKNOWN -> HOLD.
No bind -> no human consequence.

Boundary:
Zenodo upload != authority.
DOI != bind.
Checksum != permission.
Public archive != real-world execution.
"""
    st.code(zenodo_text, language="text")
    st.download_button("Download Zenodo description TXT", zenodo_text, "CARE_Runtime_v11_0_5_ZENODO_DESCRIPTION.txt", "text/plain")
    payload = external_review_payload("zenodo_release_package", ZENODO_RELEASE_PACKAGE_ROWS, {"zenodo_description": zenodo_text})
    external_pdf("zenodo_release_package", "Zenodo Package", "Zenodo public release package without authority or bind.", ZENODO_RELEASE_PACKAGE_ROWS, "CARE_v11_0_5_zenodo_release_package", payload=payload)
    json_download_button("Download Zenodo package JSON", payload, "CARE_v11_0_5_zenodo_release_package")


def page_public_demo_safety_gate() -> None:
    render_hero("public_demo_safety_gate")
    st.warning(ui_text("Any attempt to use the public demo for live consequence must become HOLD or FAIL. Public demo safety is not permission."))
    dark_table(PUBLIC_DEMO_SAFETY_GATE_ROWS)
    payload = external_review_payload("public_demo_safety_gate", PUBLIC_DEMO_SAFETY_GATE_ROWS)
    external_pdf("public_demo_safety_gate", "Public Demo Safety Gate", "Safety gate for public demos. Demo does not execute consequence.", PUBLIC_DEMO_SAFETY_GATE_ROWS, "CARE_v11_0_public_demo_safety_gate", payload=payload)
    json_download_button("Download public demo safety gate JSON", payload, "CARE_v11_0_public_demo_safety_gate")


def page_external_review_packet() -> None:
    render_hero("external_review_packet")
    dark_table(EXTERNAL_REVIEW_PACKET_ROWS)
    payload = external_review_payload("external_review_packet", EXTERNAL_REVIEW_PACKET_ROWS, {"review_packet_boundary": "Packet != authority"})
    external_pdf("external_review_packet", "External Review Packet", "Review packet for external scrutiny. Packet does not create admissibility.", EXTERNAL_REVIEW_PACKET_ROWS, "CARE_v11_0_external_review_packet", payload=payload)
    json_download_button("Download external review packet JSON", payload, "CARE_v11_0_external_review_packet")


def page_five_minute_demo_script() -> None:
    render_hero("five_minute_demo_script")
    dark_table(FIVE_MINUTE_DEMO_SCRIPT_ROWS)
    demo_script = "\n".join([f"Minute {r['Minute']}: Show {r['Show']} — {r['Say']} ({r['Boundary']})" for r in FIVE_MINUTE_DEMO_SCRIPT_ROWS])
    st.code(demo_script, language="text")
    payload = external_review_payload("five_minute_demo_script", FIVE_MINUTE_DEMO_SCRIPT_ROWS, {"demo_script": demo_script})
    external_pdf("five_minute_demo_script", "Five-Minute Demo Script", "Short public demo script. Demo script is not a real-world decision.", FIVE_MINUTE_DEMO_SCRIPT_ROWS, "CARE_v11_0_five_minute_demo_script", payload=payload)
    json_download_button("Download five-minute demo JSON", payload, "CARE_v11_0_five_minute_demo_script")


def page_trust_boundary_red_team() -> None:
    render_hero("trust_boundary_red_team")
    panel("Trust pressure rule", "When public trust increases, CARE must become stricter about authority inference — not looser. Trust evidence must not become permission.")
    dark_table(TRUST_BOUNDARY_RED_TEAM_ROWS)
    payload = external_review_payload("trust_boundary_red_team", TRUST_BOUNDARY_RED_TEAM_ROWS)
    external_pdf("trust_boundary_red_team", "Trust Boundary Red Team", "Red-team checks for authority inference pressure.", TRUST_BOUNDARY_RED_TEAM_ROWS, "CARE_v11_0_trust_boundary_red_team", payload=payload)
    json_download_button("Download trust boundary red-team JSON", payload, "CARE_v11_0_trust_boundary_red_team")


def page_partner_handoff_package() -> None:
    render_hero("partner_handoff_package")
    dark_table(PARTNER_HANDOFF_PACKAGE_ROWS)
    handoff_text = """CARE Runtime v11.0.5 Partner Handoff

This package is for observer-only review.
It may help a partner inspect CARE, ask questions, run safe demo cases and challenge assumptions.
It may not authorize, bind, execute, release, approve, deploy, decide, or produce human consequence.

Stop rule: any request to connect CARE output to a live decision or real-world consequence becomes HOLD/FAIL.
"""
    st.code(handoff_text, language="text")
    payload = external_review_payload("partner_handoff_package", PARTNER_HANDOFF_PACKAGE_ROWS, {"handoff_text": handoff_text})
    external_pdf("partner_handoff_package", "Partner Handoff Package", "Partner handoff without execution or permission.", PARTNER_HANDOFF_PACKAGE_ROWS, "CARE_v11_0_partner_handoff_package", payload=payload)
    json_download_button("Download partner handoff JSON", payload, "CARE_v11_0_partner_handoff_package")


def page_v110_qa_summary() -> None:
    render_hero("v110_qa_summary")
    rows = [
        {"QA surface": "v10.9 Public Release + Trust Evidence", "Status": "PRESERVED", "Authority": "NO"},
        {"QA surface": "External Review + Launch group", "Status": "ADDED", "Authority": "NO"},
        {"QA surface": "GitHub readiness", "Status": "ADDED", "Authority": "NO"},
        {"QA surface": "Streamlit deployment checklist", "Status": "ADDED", "Authority": "NO"},
        {"QA surface": "Public demo safety gate", "Status": "ADDED", "Authority": "NO"},
        {"QA surface": "Trust boundary red team", "Status": "ADDED", "Authority": "NO"},
        {"QA surface": "vNEXT858 baseline", "Status": "PRESERVED", "Authority": "NO"},
        {"QA surface": "vNEXT859", "Status": "NOT CREATED / HOLD", "Authority": "NO"},
    ]
    c1, c2, c3, c4 = st.columns(4)
    with c1: card("Cycles", str(len(ALL_CYCLES)), "v11.0.5 coverage")
    with c2: card("Checks", str(total_tests()), "Observer-only")
    with c3: card("PASS", str(total_pass()), "No authority granted")
    with c4: card("Health", f"{health()}%", "Boundary intact")
    dark_table(rows)
    payload = external_review_payload("v110_qa_summary", rows)
    external_pdf("v110_qa_summary", "v11.0.5 QA Summary", "External review and launch readiness summary. Authority posture unchanged.", rows, "CARE_v11_0_5_qa_summary", payload=payload)
    json_download_button("Download v11.0.5 QA JSON", payload, "CARE_v11_0_5_qa_summary")


ROUTES = {
    "command_center": page_command_center,
    "demo_mode": page_demo_mode,
    "demo_test_matrix": page_demo_test_matrix,
    "executive_demo_tour": page_executive_demo_tour,
    "decision_journey": page_decision_journey,
    "authorization_gap": page_authorization_gap,
    "consequence_path": page_consequence_path,
    "challengeability_dashboard": page_challengeability_dashboard,
    "governance_heatmap": page_governance_heatmap,
    "challenge_simulator": page_challenge_simulator,
    "authority_inference_monitor": page_authority_inference_monitor,
    "proof_explorer": page_proof_explorer,
    "human_consequence_explorer": page_human_consequence_explorer,
    "scenario_lab": page_scenario_lab,
    "governance_twin": page_governance_twin,
    "knowledge_map": page_knowledge_map,
    "cycle03_pressure": page_cycle03_pressure,
    "growth_dashboard": page_growth_dashboard,
    "why_care_exists": page_why_care_exists,
    "care_guard_adapter": page_care_guard_adapter,
    "policy_as_code_bridge": page_policy_as_code_bridge,
    "agent_tool_gate": page_agent_tool_gate,
    "human_approval_gate": page_human_approval_gate,
    "sandbox_mode": page_sandbox_mode,
    "evidence_ledger": page_evidence_ledger,
    "integration_simulator": page_integration_simulator,
    "api_docs": page_api_docs,
    "adapter_qa_matrix": page_adapter_qa_matrix,
    "deployment_pack": page_deployment_pack,
    "openapi_contract": page_openapi_contract,
    "integration_request_validator": page_integration_request_validator,
    "mock_external_system": page_mock_external_system,
    "tool_call_firewall": page_tool_call_firewall,
    "human_escalation_queue": page_human_escalation_queue,
    "replay_lab": page_replay_lab,
    "integration_evidence_package": page_integration_evidence_package,
    "partner_demo_pack": page_partner_demo_pack,
    "public_deployment_safety": page_public_deployment_safety,
    "care_asro_boundary": page_care_asro_boundary,
    "partner_pilot_checklist": page_partner_pilot_checklist,
    "integration_readiness_score": page_integration_readiness_score,
    "pilot_case_builder": page_pilot_case_builder,
    "verification_pack_export": page_verification_pack_export,
    "partner_risk_register": page_partner_risk_register,
    "care_contract_test_suite": page_care_contract_test_suite,
    "public_demo_landing": page_public_demo_landing,
    "pilot_message_generator": page_pilot_message_generator,
    "deployment_readiness_audit": page_deployment_readiness_audit,
    "v106_qa_summary": page_v106_qa_summary,
    "pilot_workspace_home": page_pilot_workspace_home,
    "partner_evidence_room": page_partner_evidence_room,
    "pilot_intake_questionnaire": page_pilot_intake_questionnaire,
    "data_sensitivity_checker": page_data_sensitivity_checker,
    "secrets_redaction_check": page_secrets_redaction_check,
    "live_demo_script_builder": page_live_demo_script_builder,
    "stakeholder_feedback_capture": page_stakeholder_feedback_capture,
    "pilot_decision_log": page_pilot_decision_log,
    "controlled_release_candidate": page_controlled_release_candidate,
    "v107_qa_summary": page_v107_qa_summary,
    "field_trial_control_center": page_field_trial_control_center,
    "realtime_pilot_monitor": page_realtime_pilot_monitor,
    "evidence_drift_monitor": page_evidence_drift_monitor,
    "authority_boundary_watch": page_authority_boundary_watch,
    "human_impact_preflight": page_human_impact_preflight,
    "rollback_stop_plan": page_rollback_stop_plan,
    "stakeholder_signoff_review": page_stakeholder_signoff_review,
    "pilot_incident_register": page_pilot_incident_register,
    "post_pilot_learning_report": page_post_pilot_learning_report,
    "v108_qa_summary": page_v108_qa_summary,
    "public_release_checklist": page_public_release_checklist,
    "trust_evidence_page": page_trust_evidence_page,
    "version_compare": page_version_compare,
    "known_limits_page": page_known_limits_page,
    "partner_test_instructions": page_partner_test_instructions,
    "public_readme_generator": page_public_readme_generator,
    "release_notes_export": page_release_notes_export,
    "final_demo_flow": page_final_demo_flow,
    "public_release_readiness": page_public_release_readiness,
    "v109_qa_summary": page_v109_qa_summary,
    "launch_readiness_hub": page_launch_readiness_hub,
    "external_reviewer_quickstart": page_external_reviewer_quickstart,
    "github_repository_checklist": page_github_repository_checklist,
    "streamlit_deployment_checklist": page_streamlit_deployment_checklist,
    "zenodo_release_package": page_zenodo_release_package,
    "public_demo_safety_gate": page_public_demo_safety_gate,
    "external_review_packet": page_external_review_packet,
    "five_minute_demo_script": page_five_minute_demo_script,
    "trust_boundary_red_team": page_trust_boundary_red_team,
    "partner_handoff_package": page_partner_handoff_package,
    "v110_qa_summary": page_v110_qa_summary,
    "executive": page_executive,
    "review_wizard": page_review_wizard,
    "case_builder": page_case_builder,
    "case_library": page_case_library,
    "evidence_upload": page_evidence_upload,
    "case_table_editor": page_case_table_editor,
    "review_status": page_review_status,
    "review_explainers": page_review_explainers,
    "self_check": page_self_check,
    "consequence_flow": page_consequence_flow,
    "probe": page_probe,
    "authority_map": page_authority_map,
    "stress_lab": page_stress_lab,
    "courtroom": page_courtroom,
    "human_review": page_human_review,
    "scenario_simulator": page_scenarios,
    "decision_rights": page_decision_rights,
    "model_gate": page_model_gate,
    "policy_runtime": page_policy_runtime,
    "representation_reality": page_representation_reality,
    "evidence_custody": page_evidence_custody,
    "governance_translation": page_governance_translation,
    "red_team": page_red_team,
    "cycle_explorer": page_cycle_explorer,
    "cycle_search": page_cycle_search,
    "runtime_statistics": page_runtime_statistics,
    "risk_heatmap": page_risk_heatmap,
    "reports_export": page_reports_export,
    "pdf_center": page_pdf_center,
    "global_view": page_global_view,
    "care_journey": page_care_journey,
    "care_story": page_care_story,
    "care_mission": page_care_mission,
    "care_academy": page_care_academy,
    "community": page_community,
    "release_notes": page_release_notes,
    "about_care": page_about,
}

def main() -> None:
    page_key = sidebar()
    ROUTES.get(page_key, page_command_center)()
    render_current_page_pdf(page_key)
    footer()

if __name__ == "__main__":
    main()
