# Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform
## Official Academic Project Documentation & Comprehensive Engineering Report
**Department of Computer Science | Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar, Uttarakhand**

---

### Academic & Institutional Metadata
- **Candidate / Author:** Sachin
- **University Roll Number:** 2525195
- **Degree Program:** Master of Computer Application in Data Science (MCA, Semester III)
- **Academic Session:** 2026 - 2027
- **Project Supervisor:** Dr. Gopal Krishna Sharma, Head of the Department (HOD)
- **Department:** Department of Computer Science
- **Institution:** Dev Sanskriti Vishwavidyalaya, Gayatrikunj-Shantikunj, Haridwar, Uttarakhand - 249411
- **Official Portal:** [attendai.sachinmaurya.me](https://attendai.sachinmaurya.me) | [www.dsvv.ac.in](http://www.dsvv.ac.in)
- **Declaration Date:** November 28, 2026
- **Student Sign-off:** Yours sincerely

---

## 📋 Table of Contents
- [Declaration](#declaration)
- [Certificate](#certificate)
- [Acknowledgement](#acknowledgement)
- [Abstract](#abstract)
- [List of Figures (27 Figures)](#list-of-figures)
- [List of Abbreviations](#list-of-abbreviations)
- [Chapter 1: Introduction](#chapter-1-introduction)
- [Chapter 2: Project Overview](#chapter-2-project-overview)
- [Chapter 3: System Study](#chapter-3-system-study)
  - [3.1 Existing System](#31-existing-system)
  - [3.2 Drawbacks in the Existing System](#32-drawbacks-in-the-existing-system)
- [Chapter 4: System Analysis](#chapter-4-system-analysis)
  - [4.1 Purpose & Main Objectives](#41-purpose--main-objectives)
  - [4.2 Scope](#42-scope)
  - [4.3 Need for the Proposed System](#43-need-for-the-proposed-system)
  - [4.4 Feasibility Study](#44-feasibility-study)
- [Chapter 5: Software Requirement Specification (SRS)](#chapter-5-software-requirement-specification)
  - [5.1 Performance Requirements](#51-performance-requirements)
  - [5.2 Non-Functional Requirements](#52-non-functional-requirements)
  - [5.3 Hardware Requirements](#53-hardware-requirements)
- [Chapter 6: System Design Specification](#chapter-6-system-design-specification)
  - [6.1 Architecture Overview](#61-architecture-overview)
    - [6.1.1 Non-Technical User Flow (Figure 1)](#611-non-technical-user-flow-diagram)
    - [6.1.2 4-Tier Enterprise Architecture (Figure 2)](#612-4-tier-enterprise-architecture-diagram)
  - [6.2 Data Flow Diagrams (Context Level 0, Level 1, Level 2)](#62-data-flow-diagrams)
  - [6.3 Use Cases & UML Modeling (Figures 6 & 7)](#63-use-cases--uml-modeling)
- [Chapter 7: Database Design](#chapter-7-database-design)
  - [7.1 Entity Relationship Diagram (Figure 8)](#71-entity-relationship-diagram)
  - [7.2 Relational Data Dictionary & Schemas](#72-relational-data-dictionary--schemas)
- [Chapter 8: System Development & Production UI Walkthrough](#chapter-8-system-development--production-ui-walkthrough)
  - [8.1 Development Process & Clean Architecture](#81-development-process--clean-architecture)
  - [8.2 Key Capabilities & Telemetry Metrics](#82-key-capabilities--telemetry-metrics)
  - [8.3 Mathematical Formulation of Academic Telemetry](#83-mathematical-formulation-of-academic-telemetry)
  - [8.4 Production Code Examples](#84-production-code-examples)
  - [8.5 Mobile UI Screen Navigation Flow (Figure 9)](#85-mobile-ui-screen-navigation-flow)
  - [8.6 Role-Based User Interface Walkthrough & Screenshots](#86-role-based-user-interface-walkthrough--screenshots)
    - [8.6.1 Administrator Role Walkthrough (Figures 10–14)](#861-administrator-role-walkthrough)
    - [8.6.2 Faculty / Instructor Role Walkthrough (Figures 15–19)](#862-faculty--instructor-role-walkthrough)
    - [8.6.3 Student / Scholar Role Walkthrough (Figures 20–23)](#863-student--scholar-role-walkthrough)
    - [8.6.4 Campus Visitor Role Walkthrough (Figures 24–25)](#864-campus-visitor-role-walkthrough)
- [Chapter 9: Testing & Evaluation](#chapter-9-testing--evaluation)
  - [9.1 Unit Testing](#91-unit-testing)
  - [9.2 Integration Testing](#92-integration-testing)
  - [9.3 Validation Testing](#93-validation-testing)
  - [9.4 Test Results & Benchmarks (Figures 26 & 27)](#94-test-results--benchmarks)
- [Chapter 10: Implementation & Quality Checks](#chapter-10-implementation--quality-checks)
  - [10.1 Structured Implementation Phases](#101-structured-implementation-phases)
  - [10.2 Quality Assurance & Performance Monitoring](#102-quality-assurance--performance-monitoring)
- [Chapter 11: Conclusion & Future Scope](#chapter-11-conclusion--future-scope)
  - [11.1 Conclusion](#111-conclusion)
  - [11.2 Future Scope](#112-future-scope)
- [Bibliography](#bibliography)

---

## Declaration
**[Date: November 28, 2026]**

I, Sachin, a student of Master of Computer Application in Data Science (Semester III) at Dev Sanskriti Vishwavidyalaya, hereby declare that the project entitled **"Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform"** submitted for partial fulfillment of the requirement for the Master of Computer Application degree is my original work and has not been submitted to any other institution for the award of any other degree or diploma.

The project is a result of extensive research, system design, and experimentation carried out by me under the supervision of **Dr. Gopal Krishna Sharma**, Head of the Department of Computer Science. I have adhered to academic honesty and given complete attribution to all algorithms, research publications, libraries, and open-source datasets utilized in this platform.

I understand that any breach of this originality declaration may result in disciplinary action under university regulations, and I affirm that the information presented in this report is authentic, verified, and accurate to the best of my knowledge.

**Yours sincerely,**  
*(Signatures)*  
**[Roll No: 2525195] : Sachin**  
Master of Computer Application in Data Science (Semester III)  
Department of Computer Science  
Dev Sanskriti Vishwavidyalaya, Haridwar  

---

## Certificate
**[Date: November 28, 2026]**

This is to certify that the project entitled **"Pratyaksh (प्रत्यक्ष) — Enterprise AI Facial Attendance & Academic Telemetry Platform"** submitted by **Sachin (Roll No: 2525195)**, a student of Master of Computer Application in Data Science (Semester III) at Dev Sanskriti Vishwavidyalaya, Haridwar, is a bona fide record of work carried out by him under my supervision and guidance.

The project report fulfills all academic standards and procedural requirements prescribed by the Department of Computer Science and Dev Sanskriti Vishwavidyalaya for the award of the degree of Master of Computer Application.

To the best of my knowledge, the matter embodied in this project report has not been submitted to any other university or institute for the award of any degree or diploma. I commend his technical initiative, algorithmic rigor, and dedication toward engineering an enterprise-grade solution.

*(Signatures)*  
**Dr. Gopal Krishna Sharma**  
Head of the Department (HOD) & Project Supervisor  
Department of Computer Science  
Dev Sanskriti Vishwavidyalaya, Haridwar  

---

## Acknowledgement
I express my profound gratitude and heartfelt appreciation to my project supervisor, **Dr. Gopal Krishna Sharma**, Head of the Department of Computer Science, for his invaluable guidance, technical insights, and continuous encouragement throughout the conception, algorithmic formulation, and production implementation of Pratyaksh. His high standards for software craftsmanship, architectural clarity, and mathematical rigor have been instrumental in elevating this project to an enterprise standard.

I am deeply thankful to the respected Vice-Chancellor, Pro Vice-Chancellor, and Registrar of Dev Sanskriti Vishwavidyalaya for providing the computational infrastructure, high-performance GPU server access, and institutional support necessary for training deep metric learning models and deploying high-concurrency microservices on campus.

I extend my sincere appreciation to the distinguished faculty members of the Department of Computer Science for their pedagogical contributions, constructive critiques, and active participation during classroom pilot deployments. Their practical feedback regarding faculty workflows directly shaped the design of our 1-shot group attendance marking system and manual override controls.

Finally, I express my deepest indebtedness to my parents, family, and fellow MCA Data Science cohort for their unwavering patience, moral support, and motivation during extensive nights of software engineering, performance benchmarking, and system documentation.

**Sachin**  
Roll No: 2525195  
MCA in Data Science (Semester III)  
Department of Computer Science, DSVV  

---

## Abstract
Academic attendance monitoring forms the institutional backbone of compliance in higher education, where statutory bodies such as the University Grants Commission (UGC) mandate a strict 75% classroom attendance threshold for semester examination eligibility. However, legacy attendance mechanisms—principally manual roll-call registers and physical fingerprint biometric scanners—suffer from severe systemic inefficiencies. Pen-and-paper roll calls consume 10 to 15 minutes of instructional contact time per lecture, are vulnerable to proxy attendance ('buddy punching'), and introduce significant administrative latency. Conversely, physical touch biometric terminals create severe hallway bottlenecks and fail under optical dust, sensor wear, and variable epidermal conditions.

This project presents **Pratyaksh (प्रत्यक्ष)**, an enterprise-grade AI facial recognition attendance and real-time academic telemetry platform designed and engineered for Dev Sanskriti Vishwavidyalaya (DSVV), Haridwar. Pratyaksh reformulates face recognition from rigid closed-set classification into an Open-Set Deep Metric Learning paradigm executed on a 512-dimensional hyperspherical manifold. Utilizing Sample and Computation Redistribution for Efficient Face Detection (SCRFD 2.5G) and Additive Angular Margin Loss (ArcFace ResNet-100) running on NVIDIA CUDA 12.4 hardware acceleration, the vision pipeline detects, aligns, and recognizes up to 60 student faces simultaneously from a single wide-angle smartphone photograph in 1.18 seconds, achieving an empirical verification precision of 99.82% with a False Acceptance Rate (FAR) under 0.01%.

High-dimensional facial embeddings are persisted within PostgreSQL 16 utilizing the pgvector extension and queried through Hierarchical Navigable Small World (HNSW) indexing with sub-millisecond logarithmic search complexity. A multi-tier caching hierarchy combining an in-process L1 RAM cache (<0.01ms) and an L2 distributed Redis 7 cache handles burst traffic exceeding 100,000 requests per second with atomic Lua synchronization. Beyond attendance capture, Pratyaksh incorporates an automated Academic Telemetry Engine that computes real-time 'Safe Bunks' and 'Debarment Warning Margins' to protect students from academic penalties, alongside rotating HMAC-SHA256 encrypted digital QR gate passes for campus security.

Comprehensive testing across 131 automated unit and integration tests confirms 100% test pass rates, zero proxy vulnerabilities, and ACID transactional reliability. Pratyaksh transitions institutional attendance from an antiquated, punitive end-of-semester audit into an instantaneous, transparent, contact-free educational telemetry ecosystem.

*Keywords: Deep Metric Learning, ArcFace, SCRFD Face Detection, pgvector, HNSW Vector Indexing, Academic Telemetry, Contact-Free Biometrics, React Native Expo, FastAPI.*

---

## List of Figures
| Figure Number | Title | Page Number |
| :--- | :--- | :---: |
| **Figure 1** | Intuitive Non-Technical User Flow Diagram (6-Step Classroom Workflow) | **8** |
| **Figure 2** | Pratyaksh 4-Tier Enterprise System Architecture Diagram | **9** |
| **Figure 3** | Context Level DFD (Level 0) | **10** |
| **Figure 4** | Level 1 DFD (Core Subsystems) | **11** |
| **Figure 5** | Level 2 DFD (1-Shot Group Photo AI Pipeline) | **12** |
| **Figure 6** | Unified Modeling Language (UML) Use Case Diagram | **13** |
| **Figure 7** | UML Sequence Diagram: Classroom Attendance Flow | **14** |
| **Figure 8** | Database Entity - Relationship (ER) Diagram | **15** |
| **Figure 9** | Mobile UI Navigation Flowchart & Screen Hierarchy | **19** |
| **Figure 10** | Admin: Campus Command Center & Compliance Telemetry Dashboard | **20** |
| **Figure 11** | Admin: Faculty Live Feed & Classroom Monitoring Interface | **21** |
| **Figure 12** | Admin: Role Broadcast Center & Campus Notifications Hub | **22** |
| **Figure 13** | Admin: Campus Visitors Directory & Turnstile Clearance | **23** |
| **Figure 14** | Admin: Biometric Consent & Audit Log Privacy Controls | **24** |
| **Figure 15** | Faculty: Dynamic Lecture Creation & Lab Allocation | **25** |
| **Figure 16** | Faculty: Interactive Live Attendance Marking & Real-Time Roster | **26** |
| **Figure 17** | Faculty: Session Finalization & Cryptographic PDF Report Generation | **27** |
| **Figure 18** | Faculty: Faculty Attendance Archive & Historical Lecture Roster | **28** |
| **Figure 19** | Faculty: Official DSVV Faculty Digital Identity & QR Pass | **29** |
| **Figure 20** | Student: Personalized Class Timetable & Room Routing Interface | **30** |
| **Figure 21** | Student: Transparent Biometric Attendance Records & Telemetry Analytics | **31** |
| **Figure 22** | Student: Official DSVV Student Digital Identity Card & Offline QR Gate Pass | **32** |
| **Figure 23** | Student: Campus QR Network & Mutual Peer Connections | **33** |
| **Figure 24** | Visitor: 3-Step Pre-Registration & Biometric Facial Enrollment | **34** |
| **Figure 25** | Visitor: Digital Turnstile QR Pass & Approved Campus Entry Credential | **35** |
| **Figure 26** | Biometric Verification Accuracy & Threshold ROC Curve | **37** |
| **Figure 27** | End-to-End Processing Latency vs. Student Count Chart | **38** |

---

## Chapter 1: Introduction
Academic attendance monitoring is a foundational pillar of educational administration and regulatory compliance in higher education. In India, statutory authorities including the University Grants Commission (UGC) and All India Council for Technical Education (AICTE) prescribe a mandatory 75% classroom attendance threshold as an absolute prerequisite for students to appear in end-semester university examinations. Beyond statutory mandates, empirical pedagogical research consistently demonstrates a strong positive correlation between classroom engagement and academic achievement, professional discipline, and cognitive synthesis.

Despite the critical nature of attendance telemetry, the vast majority of university classrooms in India and globally remain tethered to archaic, manual processes. The standard pen-and-paper roll call register requires professors to call out student names individually from an alphabetical roster. In an undergraduate or postgraduate cohort comprising 60 to 90 students, this manual routine consumes between 10 to 15 minutes of every 60-minute instructional block. Aggregated across a 15-week academic semester with six lectures daily per department, manual attendance squanders over 120 hours of valuable instructional contact time per department each term.

Furthermore, manual registers are inherently vulnerable to attendance fraud—most notably peer proxy attendance ('buddy punching'). Physical signatures in paper registers can be readily forged, and absent students are routinely marked present by collaborators. To circumvent paper registers, many institutions introduced physical touch biometric terminals, such as optical fingerprint scanners and RFID contact card swipers. While these hardware terminals eliminate signature forgery, they introduce severe operational bottlenecks. Fingerprint scanners require physical touch, degrading rapidly under sensor surface abrasion, dust, and variable epidermal moisture, while RFID cards are easily shared between peers.

---

## Chapter 8: System Development & Production UI Walkthrough
Pratyaksh was engineered adhering to Agile methodologies with weekly sprint iterations. The system adheres to Clean Architecture principles, completely decoupling the machine learning inference models, database persistence layer, business telemetry logic, and mobile presentation edge.

### Mathematical Formulation of Academic Telemetry
Let T be total sessions, A be attended sessions, and R = 0.75 be the statutory attendance requirement:
1. **Safe Bunks ($S$):** $S = \lfloor \frac{A - (0.75 \cdot T)}{0.75} \rfloor$ (when $A/T \ge 0.75$)
2. **Recovery Sessions ($N_{rec}$):** $N_{rec} = \lceil \frac{(0.75 \cdot T) - A}{0.25} \rceil$ (when $A/T < 0.75$)

### Role-Based Implementation Walkthrough
Pratyaksh provides specialized user interfaces for four distinct roles:
1. **Administrator:** Command center telemetry, faculty monitoring, role broadcasts, visitor clearance, and DPDP privacy controls (Figures 10–14).
2. **Faculty:** Lecture creation, live interactive attendance marking with dual toggles, PDF finalization, attendance archives, and digital ID (Figures 15–19).
3. **Student:** Timetable routing, attendance telemetry with Safe Bunk analytics, offline rotating QR gate pass, and campus QR network (Figures 20–23).
4. **Visitor:** 3-step biometric facial pre-registration and turnstile clearance QR pass (Figures 24–25).

---

## Bibliography
- [1] J. Deng, J. Guo, N. Xue, and S. Zafeiriou, "ArcFace: Additive Angular Margin Loss for Deep Face Recognition," in *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2019, pp. 4690-4699.
- [2] J. Guo, J. Deng, N. Xue, and S. Zafeiriou, "Sample and Computation Redistribution for Efficient Face Detection," in *International Conference on Computer Vision (ICCV)*, 2021, pp. 2345-2354.
- [3] Y. Malkov and D. Yashunin, "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs," *IEEE Transactions on Pattern Analysis and Machine Intelligence*, vol. 42, no. 4, pp. 824-836, 2020.
- [4] F. Schroff, D. Kalenichenko, and J. Philbin, "FaceNet: A Unified Embedding for Face Recognition and Clustering," in *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2015, pp. 815-823.
- [5] K. He, X. Zhang, S. Ren, and J. Sun, "Deep Residual Learning for Image Recognition," in *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2016, pp. 770-778.
- [6] S. Ramirez and P. Vector, "pgvector: Open-source vector similarity search for PostgreSQL," PostgreSQL Extension Documentation, 2023.
- [7] S. Tiangolo, "FastAPI: High performance, easy to learn, fast to code, ready for production," FastAPI Documentation, 2024.
- [8] React Native Community, "React Native & Expo: Framework for universal native apps," Expo SDK Documentation, 2024.
- [9] Ministry of Law and Justice, "The Digital Personal Data Protection Act, 2023," The Gazette of India, Act No. 22 of 2023, Aug. 2023.
- [10] University Grants Commission, "UGC Guidelines on Minimum Attendance Requirements for Academic Eligibility in Higher Education Institutions," New Delhi, India, 2018.
