# SIGNBRIDGE
## Software Requirements Specification (SRS)

**Project title:** SIGNBRIDGE: AI-Powered Indian Sign Language Practice and Recognition System  
**Project group:** MLG-2  
**Team:** Drishti Verma, Kshitiz Singh Bhadouriya, Lakshya Tomar  
**Course:** IT 38505 – Machine Learning  
**Document status:** Revised proposal for review  
**Version:** 2.0  
**Last updated:** 27 December 2026

> **Confidentiality:** This document describes a proposed product and its development direction. Do not publish participant data, consent records, private pilot information or confidential commercial discussions in public repositories. Confirm repository and document access settings with the project guide.

---

## 1. Executive summary

SIGNBRIDGE is an AI-powered Indian Sign Language (ISL) practice coach designed initially for parents and trainee teachers who want to communicate more effectively with deaf children. The product will help a learner study a curated set of useful ISL signs, practise them in front of a camera and receive automated feedback on whether the observed gesture matches the selected target sign.

The machine-learning system will use computer vision to process hand landmarks and classify a defined vocabulary. Static signs and dynamic signs will be treated as separate tasks. The first proposed model is a Random Forest classifier for supported static signs; an LSTM-based sequence classifier will be evaluated for selected dynamic signs, subject to suitable labelled video data. Model performance will be evaluated on signers excluded from training.

The product will include a web application and a dedicated mobile application. A learning assistant will provide structured explanations, practice prompts and feedback grounded in the validated sign inventory and the learner's model results. The initial release is a learning aid for a limited, clearly disclosed vocabulary. It is not a full sentence-level ISL translator and is not a replacement for qualified sign-language teachers or interpreters.

## 2. Problem statement

Parents and trainee teachers of deaf children may not know enough ISL to communicate comfortably in everyday situations. Learning resources can demonstrate signs, but learners may still struggle to practise independently and determine whether their own hand movements are close to the taught sign.

SIGNBRIDGE proposes to address this practice gap by combining curated ISL learning content with camera-based recognition and feedback. The product hypothesis is that schools, training centres or CSR-supported programmes may pay for a structured learning tool, while parents and individual learners can access a free or sponsored learning experience.

This problem and willingness-to-pay hypothesis must be validated through interviews and a pilot; they are not assumed to be proven.

## 3. Product vision and objectives

### 3.1 Vision
Make everyday ISL practice more accessible by helping parents and teachers learn useful signs and receive immediate, understandable practice feedback.

### 3.2 Initial objectives
1. Build a validated, limited-vocabulary ISL learning experience.
2. Develop and evaluate ML models for static and selected dynamic signs.
3. Provide camera-based practice with confidence-aware feedback.
4. Offer structured learning content and progress tracking.
5. Test usability and learning outcomes with parents or trainee teachers through a supervised pilot.
6. Assess whether schools or CSR sponsors have a credible reason to fund continued use.

### 3.3 Success measures
- Macro F1 and per-class precision, recall and F1 on a signer-independent test set.
- Confusion matrix and performance by sign.
- Inference latency and supported-device performance.
- Learner pre-test versus post-test performance on the taught sign set.
- Percentage of practice attempts correctly identified by a qualified ISL reviewer during pilot evaluation.
- Pilot completion, repeat practice and user feedback.
- Written expressions of interest from potential institutional customers.

Targets will be finalized after the dataset audit and baseline experiments. No accuracy or commercial traction is claimed at this proposal stage.

## 4. Intended users and stakeholders

**Primary learners**
- Parents or guardians of deaf children who want to learn everyday signs.
- Trainee teachers and educators who need structured ISL practice.

**Institutional customers and partners**
- Schools for deaf children.
- ISL educators and qualified sign-language reviewers.
- NGOs, training centres and corporate CSR programmes.

**Other stakeholders**
- Project team, faculty guide and evaluators.
- Participants who contribute recordings to the dataset.

## 5. Scope

### 5.1 Minimum viable product
- A curated learning catalogue for a limited set of signs.
- Sign demonstration and written explanation, reviewed by an ISL-competent person.
- Camera-based practice for supported signs.
- Static-sign recognition for validated classes.
- Dynamic-sign recognition for a small selected vocabulary only if suitable video data and evaluation quality are achieved.
- Feedback such as recognised, try again, or unable to determine.
- Learner progress and practice history.
- Learning assistant for explanations, revision and guided exercises.
- Web and mobile application interfaces.

### 5.2 Future scope
- Expansion towards 100 useful daily signs after content validation.
- Larger and more diverse signer datasets.
- Facial expression, body pose, two-hand interaction and spatial information.
- Context-aware phrase and sentence-level interpretation.
- Offline inference and additional accessibility features.
- Institutional dashboards and educator-managed learning plans.

### 5.3 Explicit exclusions
- General-purpose continuous ISL translation in the first release.
- Claims that hand landmarks alone capture the full grammar of ISL.
- Replacing qualified interpreters, teachers or human communication support.
- Medical, legal, emergency or other high-stakes translation guarantees.
- Recognition of signs that are not represented in the validated training and test data.

## 6. Data and dataset strategy

### 6.1 Public research dataset
The team will investigate the INCLUDE dataset from IIT Madras, beginning with the proposed INCLUDE-50 subset for isolated dynamic ISL signs. Before use, the team must verify access conditions, licence or research-use terms, label definitions, recording quality and suitability for the selected classes. The dataset must be cited in project documentation.

WLASL is an American Sign Language dataset and must not be relabelled or treated as ISL ground truth. A still-image alphabet dataset may be considered only for the specific static classes it validly represents; it cannot substitute for dynamic ISL video.

### 6.2 Custom dataset
The team will collect a consent-based dataset to cover validated signs and local evaluation needs. The initial collection plan is a target, not a claim of completed collection:
- Recruit approximately 10 signers, subject to availability and consent.
- Select an initial vocabulary of approximately 30 high-utility signs with guidance from an ISL teacher.
- Aim for multiple usable recordings per sign per participant across more than one session.
- Record signer ID, session ID, label, task type, handedness where relevant, camera view, lighting, source and consent reference in metadata.
- Include variation in signer, background, lighting and camera position.
- Have labels and sign demonstrations reviewed by an ISL-competent person.
- Keep identifiable recordings and signed consent forms private with restricted access.

The team will not publish raw recordings or personal information in a public repository. Public release, if any, requires separate review of consent, privacy, licensing and institutional requirements.

### 6.3 Data splitting and quality
Training, validation and test partitions will be separated by signer wherever possible. A signer must not appear in both training and test sets. Duplicate or near-duplicate clips, incorrect labels, unusable frames and unclear performances will be reviewed and excluded with documented reasons.

## 7. Machine-learning approach

### 7.1 Preprocessing
- Capture image or video frames from an authorized camera stream or approved dataset.
- Use MediaPipe and/or an evaluated pose/hand-landmark pipeline to extract hand keypoints.
- Normalize coordinates and handle missing or low-quality landmark detections.
- Preserve temporal order for dynamic-sign sequences.
- Record preprocessing configuration so experiments can be reproduced.

MediaPipe is a landmark extraction component, not the team's trained classification model.

### 7.2 Static-sign model
A Random Forest classifier is the initial baseline for static signs using extracted landmark features. The team may compare an alternative only where it is evaluated on the same signer-independent split and adds measurable value.

### 7.3 Dynamic-sign model
An LSTM sequence classifier will be investigated for selected isolated dynamic signs, using labelled frame or landmark sequences. It will only be included in the release if the available video data, label quality and held-out-signer results justify it. If not, the product will clearly limit dynamic recognition rather than imply unsupported capability.

### 7.4 Evaluation
- Macro F1 as the primary classification metric, alongside per-class precision, recall and F1.
- Confusion matrix and class-wise error analysis.
- Signer-independent test evaluation.
- Robustness checks across lighting, background, camera angle and signing variation.
- Inference latency and memory use on target devices.
- Comparison against simple baselines where appropriate.

The system must return an uncertain or unsupported result when confidence or input quality is inadequate. A confidence score must not be described as a calibrated probability unless calibration has been tested.

## 8. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | A learner can create or access a learning profile, subject to the selected privacy design. |
| FR-02 | A learner can browse the supported sign catalogue and view reviewed demonstrations and explanations. |
| FR-03 | A learner can select a target sign and start a camera-based practice session after granting permission. |
| FR-04 | The system can extract relevant landmarks and classify supported static signs. |
| FR-05 | The system can evaluate selected dynamic signs when the dynamic model is available. |
| FR-06 | The practice screen displays a clear result: matched, try again, or unable to determine. |
| FR-07 | The learner can retry, view the demonstration and continue to the next exercise. |
| FR-08 | The system records learning progress and practice history with appropriate user controls. |
| FR-09 | The learning assistant can explain supported signs, generate revision prompts and guide practice using reviewed content. |
| FR-10 | The learning assistant can use model feedback where available, while distinguishing model predictions from authoritative sign-language instruction. |
| FR-11 | The web and mobile applications provide access to the core learning and practice workflows. |
| FR-12 | Camera use is permission-based, visibly indicated and stoppable by the learner. |
| FR-13 | Administrators or authorized content reviewers can manage the supported sign catalogue in the approved workflow. |

## 9. Non-functional requirements

- **NFR-01 Usability:** Core learning and practice flows should be understandable to first-time users.
- **NFR-02 Accessibility:** Use readable text, clear visual feedback and accessible controls; avoid relying on audio alone.
- **NFR-03 Performance:** Measure and report inference latency on documented devices.
- **NFR-04 Reliability:** Unsupported, occluded or low-quality gestures should produce an uncertainty response rather than a confident incorrect label.
- **NFR-05 Privacy:** Camera streams should be processed locally where feasible. Any storage or transmission must be disclosed and limited to the feature's purpose.
- **NFR-06 Security:** Protect accounts, progress records and any stored recordings with appropriate access controls.
- **NFR-07 Maintainability:** Keep data processing, model inference, API and application layers modular.
- **NFR-08 Reproducibility:** Document dataset versions, preprocessing, model parameters, splits and evaluation results.
- **NFR-09 Compatibility:** Support the agreed modern web browsers and selected Android/iOS device targets after testing.

## 10. System architecture and proposed technology

- **Web frontend:** React.js, TypeScript and Tailwind CSS.
- **Mobile application:** React Native or Flutter; final choice to be confirmed after a small camera/inference feasibility test.
- **Backend/API:** Python and FastAPI.
- **Computer vision:** OpenCV and MediaPipe or an evaluated equivalent.
- **ML:** scikit-learn Random Forest for static classification; TensorFlow/Keras or PyTorch for an LSTM sequence model if justified.
- **Database:** Supabase PostgreSQL for profiles, catalogue metadata and learning progress.
- **Deployment:** Select hosting after privacy, cost and model-runtime testing. Do not upload private participant recordings to public hosting or repositories.

The web and mobile clients will call a documented inference/API layer. The architecture must allow model versions to be replaced without rewriting the learning interface.

## 11. Customized learning assistant

**Name:** SIGNBRIDGE ISL Learning Assistant.

The assistant is a guided learning feature, not a substitute for an ISL teacher. Its responsibilities are:
- Explain a supported sign using reviewed catalogue content.
- Present practice and revision exercises for the learner's current level.
- Explain the difference between the target sign and a model prediction where the system has enough evidence.
- Recommend repetition of signs the learner frequently misses.
- Track learning progress using the application's recorded results.

The assistant must not invent sign definitions, claim that an unverified gesture is correct, or present model predictions as authoritative linguistic judgments. Its knowledge should be grounded in the approved sign catalogue and reviewed learning material.

## 12. Pilot and commercial validation

### 12.1 Initial customer hypothesis
The first institutional customer hypothesis is a school for deaf children in Indore that supports parents or trains educators. The first users may be approximately 20 parents or trainee teachers.

### 12.2 Pilot proposal
- Duration: approximately six weeks.
- Participants: target of 20 parents or trainee teachers, subject to school approval and informed consent.
- Content: a teacher-reviewed set of 30 useful signs.
- Evaluation: pre-test and post-test, practice completion, user feedback and review of selected attempts by a qualified ISL teacher.
- Proposed learning success indicator: a qualified teacher validates at least 24 of the 30 taught signs for a learner at the end of the pilot. The scoring rubric and assessment conditions must be defined with the school before the pilot.

### 12.3 Commercial hypothesis
A school or CSR sponsor may pay for an annual institutional licence while families access learning content free or through sponsorship. ₹15,000 per school per year is an initial price to test in customer interviews, not a confirmed market price or revenue forecast.

### 12.4 Evidence required
- Measurable learner improvement.
- Signer-independent ML evaluation.
- Usability feedback from actual target users.
- Written interest from potential institutional partners.
- A cost estimate for onboarding, support, hosting and content review.

## 13. Privacy, consent and ethical safeguards

- Obtain informed consent before collecting participant recordings.
- Use pseudonymous signer IDs in metadata and filenames.
- Store consent forms separately from recordings and restrict access.
- Explain the purpose, retention period and intended use of recordings.
- Provide a process for participants to withdraw consent and request deletion where applicable.
- Do not use children's recordings without appropriate guardian consent and institutional approval.
- Do not expose identifiable participant data in public GitHub repositories, demos or presentations.
- Obtain faculty/institutional review of the collection protocol and consent form before collection.
- Clearly communicate the limitations of recognition and avoid presenting the tool as a replacement for human support.

## 14. Acceptance criteria

The initial product can be considered ready for a supervised prototype demonstration when:
1. A learner can browse a reviewed subset of signs and open a practice activity.
2. The camera permission flow works and camera use is clearly indicated.
3. The static model can classify the supported test classes and report uncertainty.
4. Dynamic recognition is demonstrated only if a validated video dataset and model are available.
5. Evaluation includes a signer-independent test split, macro F1, per-class metrics and confusion matrix.
6. The learner receives understandable feedback and can retry a practice sign.
7. The Learning Assistant answers from approved learning content and does not invent unsupported sign definitions.
8. Both web and mobile application workflows are demonstrated for the agreed supported features.
9. Privacy, consent, limitations and setup instructions are documented.
10. Pilot findings are reported honestly, including negative or inconclusive results.

## 15. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Limited or inaccessible ISL video data | Verify INCLUDE access and terms early; collect a consent-based supplementary dataset. |
| Incorrect or inconsistent sign labels | Use ISL-competent review and document label provenance. |
| Two-hand occlusion and camera limitations | Test two-hand signs explicitly; report unsupported cases and explore suitable landmark pipelines. |
| Poor generalization to new signers | Split by signer and recruit diverse participants. |
| Hand-only features miss linguistic meaning | Limit claims to isolated supported signs; treat facial/body/spatial features as future work. |
| Mobile inference or camera integration takes longer than planned | Build a small technical proof first and share a common API where practical. |
| Low willingness to pay | Interview schools and CSR stakeholders before treating the price hypothesis as validated. |
| Privacy or consent failure | Restrict access, separate consent records and obtain institutional review. |

## 16. Proposed development milestones

| Phase | Deliverable |
|---|---|
| 1. Product and data validation | Confirm target users, teacher-reviewed vocabulary, INCLUDE access and collection protocol. |
| 2. Dataset preparation | Audit public data, collect consented samples, validate metadata and create signer-independent splits. |
| 3. ML baseline | Train and evaluate static Random Forest baseline; document errors and macro F1. |
| 4. Dynamic experiment | Evaluate LSTM on a suitable dynamic-sign dataset; include only if results justify it. |
| 5. Practice application | Deliver sign catalogue, camera practice, feedback and progress tracking on web and mobile. |
| 6. Learning assistant | Ground explanations and exercises in reviewed sign content and learner progress. |
| 7. Validation | Run usability and supervised learning pilot, analyze outcomes and revise the product. |
| 8. Product readiness | Complete documentation, deployment checks, privacy review and institutional pitch materials. |

## 17. Open decisions

The following must be confirmed with the faculty guide and relevant ISL educator:
- Final 30-sign pilot vocabulary and its authoritative references.
- Access, licence and permitted use of INCLUDE / INCLUDE-50.
- Whether the static alphabet is included in the first product or treated as a separate module.
- Final mobile framework after a camera and inference proof of concept.
- Dataset recruitment, consent and institutional approval process.
- Pilot school, assessment rubric and participant recruitment.
- Final hosting and data-retention arrangements.

## 18. References and project resources

- Main project repository: https://github.com/thedrishtiverma/signbridge
- Custom dataset repository and collection documentation: https://github.com/thedrishtiverma/signbridge-isl-dataset
- Dataset documentation must record the exact INCLUDE release, access route, licence/terms and citation used by the team before training.
- WLASL project page (ASL research reference only, not an ISL training source): https://dxli94.github.io/WLASL/

---

**Document note:** This SRS describes the revised proposed product and planned implementation. Features, datasets, model results, pilot outcomes and commercial assumptions must be updated as they are actually validated or completed.
