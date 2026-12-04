"""Single source of truth for the hub's Research section.

One entry = one piece of work. Conference versions that led to a journal paper are
folded into it as `earlier`. Run `python tools/build_index.py` to regenerate index.html.
Rules: full paper titles; no role labels; list every paper.
"""

ME = "Fathian R"

THEMES = [
    ("wheelchair", "Manual wheelchair propulsion"),
    ("sport", "Wearable sensing in sport"),
    ("health", "Wearables for health and daily life"),
    ("clinical", "Machine learning for clinical prediction and surgery"),
    ("robotics", "Robotics"),
]

# kind: journal | conference | thesis | project
ENTRIES = [
    # ---------------------------------------------------------------- wheelchair
    dict(theme="wheelchair", kind="journal", year=2026,
         title="Monitoring wheelchair propulsion patterns: feasibility and validity of using wearable sensors",
         authors="Fathian R, Khandan A, Rahmanifar N, Ho C, Rouhani H",
         venue="Journal of NeuroEngineering and Rehabilitation 23:14",
         image="https://rfathian.github.io/wheelchair-propulsion-patterns-jner-2026/figures/fig1_patterns.png",
         image_alt="The four manual wheelchair propulsion patterns",
         summary="Semicircular, arc, single-loop and double-loop propulsion classified from one hand IMU with wavelet features: 95% accuracy on people the model never saw.",
         links=[("Paper", "https://doi.org/10.1186/s12984-025-01823-5"),
                ("Project page", "https://rfathian.github.io/wheelchair-propulsion-patterns-jner-2026/")],
         earlier=[dict(authors="Fathian R, Khandan A, Ho C, Rouhani H",
                       title="Classifying manual wheelchair propulsion over-rim and under-rim techniques",
                       venue="Canadian Society for Biomechanics Conference, Edmonton", year=2024)]),
    dict(theme="wheelchair", kind="journal", year=2026,
         title="Hand contact vs wheel acceleration: differences in propulsion phase detection in manual wheelchair users",
         authors="Krause L, Fathian R, Abel R, Ho C, Rouhani H, Müller R, Schreff L",
         venue="Sensors 26(20):6655",
         summary="Push and recovery durations from a hand-mounted IMU (wavelet transform) against wheel acceleration from motion capture in 33 manual wheelchair users at three speeds: the two definitions of the push phase are not interchangeable.",
         links=[("Paper", "https://doi.org/10.3390/s26206655")]),
    dict(theme="wheelchair", kind="journal", year=2024,
         title="Feasibility and validity of wearable sensors for monitoring temporal parameters in manual wheelchair propulsion",
         authors="Fathian R, Khandan A, Rahmanifar N, Ho C, Rouhani H",
         venue="IEEE Journal of Biomedical and Health Informatics 28(9):5239–5246",
         image="assets/jbhi.jpg",
         image_alt="Graphical abstract: hand-mounted IMU, wavelet-based contact and release detection with cadence adaptation, estimated push and recovery durations",
         summary="Hand contact and release on the push-rim from one hand IMU, with a wavelet detector that adapts to propulsion speed. Validated against an instrumented wheelchair in 23 participants.",
         links=[("Paper", "https://doi.org/10.1109/JBHI.2024.3407525"),
                ("Project page", "https://rfathian.github.io/wheelchair-propulsion-events-jbhi-2024/")],
         earlier=[dict(authors="Fathian R, Khandan A, Ho C, Rouhani H",
                       title="Estimating push phase duration of wheelchair propulsion using hand mounted IMU",
                       venue="Topics in Spinal Cord Injury Rehabilitation 29(Suppl):233; 10th National Spinal Cord Injury Conference, Toronto. Student Competition (Technology Innovation), 2nd Place Award",
                       year=2023, link=("abstract", "https://doi.org/10.46292/sci23-1986855s")),
                  dict(authors="Fathian R, Noamani A, Ho C, Rouhani H",
                       title="Manual wheelchair stroke time estimation using hand-mounted sensor",
                       venue="CSME International Congress, Charlottetown; Progress in Canadian Mechanical Engineering vol. 4",
                       year=2021)]),
    # ---------------------------------------------------------------- sport
    dict(theme="sport", kind="journal", year=2026,
         title="A novel approach to assessing ice skating sprint performance using wearable sensors",
         authors="Khandan A, Fathian R, Chiu LZF, Carey JP, Rouhani H",
         venue="Annals of Biomedical Engineering",
         links=[("Paper", "https://doi.org/10.1007/s10439-026-04146-1")]),
    dict(theme="sport", kind="journal", year=2025,
         title="Variation of kinematic metrics with perceived fatigue in ice skating measured using wearable sensors",
         authors="Khandan A, Fathian R, Carey JP, Rouhani H",
         venue="Journal of Strength and Conditioning Research 39(10):e1178–e1187",
         links=[("Paper", "https://doi.org/10.1519/JSC.0000000000005181")]),
    dict(theme="sport", kind="journal", year=2024,
         title="Assessment of countermovement jump with and without arm swing using a single inertial measurement unit",
         authors="Fathian R, Khandan A, Chiu LZF, Rouhani H",
         venue="Sports Biomechanics 23(11):2390–2407",
         image="https://rfathian.github.io/IMU-Countermovement-Jump/static/images/IMU%20for%20Countermovement%20Jump.jpg",
         image_alt="Sequence of a countermovement jump with a sacrum-mounted IMU", cover=True,
         summary="Jump height with and without arm swing from one sacrum IMU, validated against a force plate and motion capture recorded at the same time.",
         links=[("Paper", "https://doi.org/10.1080/14763141.2022.2032296"),
                ("Free accepted manuscript", "https://ualberta.scholaris.ca/items/a2b4cbcb-9f0d-4dd2-bff2-003304ce9fe0"),
                ("Project page", "https://rfathian.github.io/IMU-Countermovement-Jump/")],
         earlier=[dict(authors="Fathian R", kind="thesis",
                       title="Biomechanical assessment of countermovement jumping using wearable technologies",
                       venue="MSc thesis, University of Alberta", year=2020,
                       link=("doi", "https://doi.org/10.7939/r3-21he-zc95")),
                  dict(authors="Fathian R, Khandan A, Chiu LZF, Rouhani H",
                       title="Jump height estimation using a single wearable inertial sensor mounted on sacrum",
                       venue="CSME International Congress, Charlottetown", year=2020,
                       link=("abstract", "https://doi.org/10.32393/csme.2020.1191")),
                  dict(authors="Fathian R, Khandan A, Chiu LZF, Rouhani H",
                       title="Vertical jump height estimation using reconstructed pelvis method in countermovement jump",
                       venue="21st Biennial Meeting of the Canadian Society for Biomechanics, Montreal", year=2020),
                  dict(authors="Fathian R, Chiu LZF, Rouhani H",
                       title="Countermovement jump phase detection using a single tri-axial accelerometer placed on the foot",
                       venue="20th Alberta Biomedical Engineering Conference, Banff", year=2019,
                       link=("programme", "https://research.ucalgary.ca/sites/default/files/BME/BME%20Archives/ab-bme-conference-2019-final-short-a.pdf"))]),
    dict(theme="sport", kind="journal", year=2023,
         title="Assessment of three-dimensional kinematics of high- and low-calibre hockey skaters on synthetic ice using wearable sensors",
         authors="Khandan A, Fathian R, Carey JP, Rouhani H",
         venue="Sensors 23(1):334",
         image="assets/hockey3d.jpg",
         image_alt="Root-mean-square error of joint angles estimated by wearable sensors during skating",
         summary="Lower-limb joint angles of hockey skaters from wearable sensors, compared between high- and low-calibre players.",
         links=[("Paper", "https://doi.org/10.3390/s23010334")],
         earlier=[dict(authors="Khandan A, Fathian R, Carey JP, Rouhani H",
                       title="Comparison of high- and low-calibre ice skaters stride time and stride length on a synthetic ice surface",
                       venue="28th Congress of the European Society of Biomechanics, Maastricht", year=2023),
                  dict(authors="Khandan A, Fathian R, Carey JP, Rouhani H",
                       title="Comparison of high- and low-calibre ice skaters stride time and stride length on a synthetic ice surface",
                       venue="CSME International Congress, Edmonton", year=2022,
                       link=("doi", "https://doi.org/10.7939/r3-g6ce-s334")),
                  dict(authors="Khandan A, Fathian R, Carey JP, Rouhani H",
                       title="Intra-subject repeatability of joint angle measurement during skating on synthetic ice",
                       venue="XXVIII Congress of the International Society of Biomechanics, Stockholm", year=2021)]),
    dict(theme="sport", kind="journal", year=2022,
         title="Measurement of temporal and spatial parameters of ice hockey skating using a wearable system",
         authors="Khandan A, Fathian R, Carey JP, Rouhani H",
         venue="Scientific Reports 12:22280",
         image="assets/hockeytemporal.jpg",
         image_alt="Skate acceleration and ground reaction force with detected stride events",
         summary="Skate-mounted IMUs detect stride events and estimate temporal and spatial skating parameters.",
         links=[("Paper", "https://doi.org/10.1038/s41598-022-26777-9")],
         earlier=[dict(authors="Khandan A, Fathian R, Carey JP, Rouhani H",
                       title="Ice-skating temporal events detection using inertial sensors data",
                       venue="21st Alberta Biomedical Engineering Conference, Banff", year=2020,
                       link=("abstract", "https://research.ucalgary.ca/sites/default/files/teams/13/21st-AB-BME-Conference-2020-LONG.docx.pdf"))]),
    # ---------------------------------------------------------------- health
    dict(theme="health", kind="journal", year=2023,
         title="Face touch monitoring using an instrumented wristband using dynamic time warping and k-nearest neighbours",
         authors="Fathian R, Phan S, Ho C, Rouhani H",
         venue="PLOS ONE 18(2):e0281778",
         image="assets/facetouch.jpg",
         image_alt="Wrist-worn IMU and the DTW processing of a face touch",
         summary="Dynamic time warping and k-nearest neighbours detect face touches from one smartwatch-style sensor, in the lab and during daily life.",
         links=[("Paper", "https://doi.org/10.1371/journal.pone.0281778"),
                ("Project page", "https://rfathian.github.io/face-touch-wristband-plosone-2023/")],
         earlier=[dict(authors="Fathian R, Phan S, Ho C, Rouhani H",
                       title="A wearable sensor to detect face touch and prevent spread of infection",
                       venue="CSME International Congress, Edmonton", year=2022,
                       link=("doi", "https://doi.org/10.7939/r3-6mgq-zh93"))]),
    dict(theme="health", kind="conference", year=2023,
         title="Exploring feasibility of using IMU data from diverse activities to detect biomechanical parameters",
         authors="Fathian R, Khandan A, Rouhani H",
         venue="23rd Alberta Biomedical Engineering Conference, Banff",
         summary="Can IMU data pooled from many activities improve the accuracy and data efficiency of biomechanical estimates? An early step towards IMU foundation models.",
         links=[("Project page", "https://rfathian.github.io/IMU-NET/")]),
    dict(theme="health", kind="conference", year=2023,
         title="Gait phase identification based on IMU and gradient-boosted models",
         authors="Fathian R, Khandan A, Nazarahari M, Rouhani H",
         venue="28th Congress of the European Society of Biomechanics, Maastricht",
         links=[("Abstract book, p. 371", "https://esbiomech.org/conference/esb2023/paper-abstracts/")]),
    dict(theme="health", kind="conference", year=2021,
         title="Sitting direction assessment for interface pressure measurement using center of pressure",
         authors="Xing K, Fathian R, Ho C, Rouhani H",
         venue="CSME International Congress, Charlottetown",
         links=[("abstract", "https://librarydocs.vre3.upei.ca/islandora/object/csme2021%3A39")]),
    # ---------------------------------------------------------------- clinical
    dict(theme="clinical", kind="journal", year=2024,
         title="Prediction of sentinel lymph node metastasis in breast cancer patients based on preoperative features: a deep machine learning approach",
         authors="Shahriarirad R, Meshkati Yazd SM, Fathian R, Fallahi M, Ghadiani Z, Nafissi N",
         venue="Scientific Reports 14:1351",
         image="https://raw.githubusercontent.com/Rfathian/breast-cancer-sln-tabnet-2024/main/figures/banner.png",
         image_alt="Project banner for sentinel lymph node prediction with TabNet",
         summary="Attention-based deep learning (TabNet) on preoperative features from 1,832 patients, compared with logistic regression.",
         links=[("Paper", "https://doi.org/10.1038/s41598-024-51244-y"),
                ("Project page", "https://github.com/Rfathian/breast-cancer-sln-tabnet-2024")]),
    dict(theme="clinical", kind="project", year=2026,
         title="Tabular foundation models for preoperative prediction of sentinel lymph node metastasis in breast cancer",
         authors="Fathian R",
         venue="Manuscript in preparation",
         image="https://raw.githubusercontent.com/Rfathian/sln-tabular-foundation-models/main/figures/banner.png",
         image_alt="Project banner for tabular foundation models on sentinel lymph node prediction",
         summary="TabPFN and TabICL against CatBoost, TabNet and logistic regression, under repeated, temporal and cross-population validation.",
         links=[("Project page", "https://github.com/Rfathian/sln-tabular-foundation-models")]),
    dict(theme="clinical", kind="conference", year=2022,
         title="Experts employ a target-locking behaviour in laparoscopic surgery",
         authors="Aghazadeh F, Fathian R, Zheng B, Tavakoli M, Rouhani H",
         venue="CSME International Congress, Edmonton",
         links=[("doi", "https://doi.org/10.7939/r3-1jyw-eq10")]),
    # ---------------------------------------------------------------- robotics
    dict(theme="robotics", kind="conference", year=2017,
         title="Optimization of the on-off angle range of the pneumatic actuators of the Shiraz University lower extremity exoskeleton",
         authors="with A. Aghamaleki Sarvestani, M. Eghtesad and A. Moeini",
         venue="Iranian Society of Mechanical Engineers Annual Conference, Tehran (in Farsi)"),
    dict(theme="robotics", kind="conference", year=2017,
         title="4-wheel robot positioning using image processing techniques and comparison of experimental data with the desirable path",
         authors="with A. Moeini, M. Eghtesad and A. Aghamaleki Sarvestani",
         venue="Iranian Society of Mechanical Engineers Annual Conference, Tehran (in Farsi)"),
    dict(theme="robotics", kind="project", year=2015,
         title="Autonomous holonomic navigation: a vision-IMU sensor fusion approach using reinforcement learning optimization",
         authors="", venue="Project, Shiraz University",
         summary="A three-wheel omni-directional robot with closed-loop motor control, visual-inertial odometry fusing IMU and fiducial-marker vision (complementary and extended Kalman filters), convex trajectory optimisation, and a Q-learning agent tuned through real-world trials."),
]

# Short "approach" note per work (sensor · method), keyed by the start of the title.
APPROACH = {
    "Monitoring wheelchair propulsion patterns": "Hand IMU · wavelet features · SVM / MLP",
    "Hand contact vs wheel acceleration": "Hand IMU · wavelet transform vs motion capture",
    "Feasibility and validity of wearable sensors": "Hand IMU · wavelet transform · cadence adaptation",
    "A novel approach to assessing ice skating sprint": "Wearable IMUs · sprint metrics",
    "Variation of kinematic metrics with perceived fatigue": "Wearable IMUs · fatigue and kinematics",
    "Assessment of countermovement jump": "Sacrum IMU · strapdown integration",
    "Assessment of three-dimensional kinematics": "Lower-limb IMUs · 3D joint angles",
    "Measurement of temporal and spatial parameters": "Skate IMUs · stride-event detection",
    "Face touch monitoring": "Wrist IMU · dynamic time warping · k-NN",
    "Exploring feasibility of using IMU data": "Multi-dataset IMU · deep learning",
    "Gait phase identification": "IMU · gradient-boosted models",
    "Sitting direction assessment": "Interface pressure · centre of pressure",
    "Prediction of sentinel lymph node": "Tabular deep learning (TabNet)",
    "Tabular foundation models": "TabPFN · TabICL · CatBoost",
    "Experts employ a target-locking": "Eye tracking · tool motion",
    "Optimization of the on-off angle": "Pneumatic exoskeleton · optimisation",
    "4-wheel robot positioning": "Mobile robot · image processing",
    "Autonomous holonomic navigation": "Vision-IMU fusion · Q-learning",
}

# Extra resources shown in the table (public only; never private repos).
DATA = {
    "Assessment of countermovement jump": ("Sample data", "https://github.com/Rfathian/IMU-Countermovement-Jump/tree/master/Dataset"),
}


def lookup(table: dict, title: str):
    for k, v in table.items():
        if title.startswith(k):
            return v
    return None

# Clarivate Journal Impact Factor, 2025 (Journal Citation Reports released June 2026),
# keyed by the start of the journal name in `venue`. Verify against JCR before changing.
IF_LABEL = "2025 Journal Impact Factor (Clarivate JCR, released June 2026)"
IMPACT_FACTOR = {
    "IEEE Journal of Biomedical and Health Informatics": "7.7",
    "Journal of NeuroEngineering and Rehabilitation": "6.0",
    "Annals of Biomedical Engineering": "5.2",
    "Scientific Reports": "4.9",
    "Sensors": "4.0",
    "Journal of Strength and Conditioning Research": "3.0",
    "PLOS ONE": "2.8",
    "Sports Biomechanics": "2.0",
}


def impact_factor(e: dict) -> str:
    if e["kind"] != "journal":
        return "—"
    for k, v in IMPACT_FACTOR.items():
        if e["venue"].startswith(k):
            return v
    return "—"

# Public coverage, awards and talks about a work (verified links only), keyed by title start.
MEDIA = {
    "Variation of kinematic metrics with perceived fatigue": [
        dict(type="news", title="AI-powered sensors predict fatigue in skaters",
             source="University of Alberta News · Feb 2026 (covers this paper)",
             url="https://www.ualberta.ca/en/news/spotlights/2026/02-feb/ai-powered-sensors-predict-fatigue-in-skaters.html")],
    "Feasibility and validity of wearable sensors": [
        dict(type="video", title="2019–20 Innovation Fund Recipients Pitch Their Projects (includes Ramin Fathian's pitch)",
             source="SMART Network · YouTube · Dec 2020",
             url="https://www.youtube.com/watch?v=AuhlL3_dSJ0", yt="AuhlL3_dSJ0"),
        dict(type="award", title="Winner of the SMART Network Innovation Fund (shoulder strain injury in wheelchair users)",
             source="Neuromuscular Control & Biomechanics Lab · Aug 2020",
             url="https://www.ncbl.ualberta.ca/news/2020/8/25/ramin-fathian-winner-of-smart-network-innovation-fund"),
        dict(type="award", title="2nd Place Award, Student Competition (Technology Innovation): push phase duration from a hand-mounted IMU",
             source="Topics in Spinal Cord Injury Rehabilitation 29(Suppl):233 · 2023",
             url="https://doi.org/10.46292/sci23-1986855s"),
        dict(type="web", title="Conference poster: estimating push phase duration with a hand-mounted IMU",
             source="10th National Spinal Cord Injury Conference, Toronto · 2023",
             url="https://rfathian.github.io/assets/pushphase.jpg")],
    "Face touch monitoring": [
        dict(type="video", title="Wearable sensors can enable remote health monitoring and telerehabilitation during a pandemic",
             source="SMART Network Mini-Symposium · YouTube · Feb 2021",
             url="https://www.youtube.com/watch?v=-wRkXwVXBUg", yt="-wRkXwVXBUg")],
    "Sitting direction assessment": [
        dict(type="video", title="Sitting direction assessment using center of pressure measured from pressure sensitive mat",
             source="Autonomous Systems Initiative · YouTube · May 2021 (talk by Kanglin Xing)",
             url="https://www.youtube.com/watch?v=aHzti7OMnBM", yt="aHzti7OMnBM")],
    "Prediction of sentinel lymph node": [
        dict(type="web", title="Cited in patent CN-118035452-A (multi-mode fusion classification with missing data)",
             source="Dimensions · patent published May 2024",
             url="https://app.dimensions.ai/details/patent/CN-118035452-A")],
    "Experts employ a target-locking": [
        dict(type="video", title="Automatic and objective surgical skill assessment (related talk by Farzad Aghazadeh)",
             source="Autonomous Systems Initiative · YouTube · May 2021",
             url="https://www.youtube.com/watch?v=17MA5khZ4rA", yt="17MA5khZ4rA")],
}

for _e in ENTRIES:
    _m = lookup(MEDIA, _e["title"])
    if _m:
        _e["media"] = _m
    if _e["title"].startswith("Feasibility and validity of wearable sensors"):
        for _x in _e.get("earlier", []):
            if _x["title"].startswith("Manual wheelchair stroke time"):
                _x["link"] = ("open access", "https://librarydocs.vre3.upei.ca/islandora/object/csme2021%3A11")
