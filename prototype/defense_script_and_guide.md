# DirGNN Project S8 Defense - Speaker Script & Presentation Guide

> **Presentation file**: [DirGNN_Project_S8_Defense.pptx](DirGNN_Project_S8_Defense.pptx)
> **Duration**: ~20 minutes + 10 min Q&A
> **Team**: Adrien Seigle, Efe Olgun, Nilsu Tüysüz, Adam Ammour, Armand Choquel
> **Course**: Pôle Projet S8, CentraleSupélec, June 2026

---

## Timing Overview

| Speaker | Name | Slides | Topic | Duration |
|---------|------|--------|-------|----------|
| 1 | **Armand** | 1–3 | Introduction, Problem, Vision | ~4 min |
| 2 | **Efe** | 4–5 | Simulation, Feature Engineering | ~4 min |
| 3 | **Adrien** | 6–7 | GNN Architecture, CIO Update | ~4 min |
| 4 | **Nilsu** | 8 | Challenges & Project Management | ~4 min |
| 5 | **Adam** | 9–13 | Small & Large Env Results, Limitations, Conclusion | ~4 min |

---

## Slide-by-Slide Script

---

### SLIDE 1 - Title Slide
**Speaker: Armand** (~30 sec)

> Good morning everyone. Thank you for being here for our Project S8 defense. Today, we, Adrien, Efe, Nilsu, Adam, and I, will present our work on **optimizing cellular networks using Directed Graph Neural Networks**.
> 
> Our project was supervised by **Alexis Arvanis** and his postdoc, **Hiba Hojeij**, whom we would like to thank for their continuous guidance throughout this semester.
> 
> We will now walk you through the problem, our approach, the challenges we overcame, and our results.

---

### SLIDE 2 - The Handover Problem
**Speaker: Armand** (~1.5 min)

> To set the stage, imagine you're streaming a video while riding a bus. As you move away from one cell tower and closer to another, the network must **seamlessly transfer your connection**. This is called a **handover**.
> 
> If it happens **too early**, you connect to a weak cell before the new one can properly serve you. If it happens **too late**, your current connection degrades before the switch occurs. And if the network gets confused, you **"ping-pong"**, rapidly bouncing between two cells with no stable connection.
> 
> To control this, cellular networks use a parameter called the **Cell Individual Offset**, or **CIO**. Think of it as a bias knob. A positive CIO from cell A to cell B says "yes, encourage this handover." A negative value says "hold off, don't switch yet."
> 
> Crucially, moving from A to B is **NOT the same** as moving from B to A. The radio conditions, user trajectories, and interference patterns differ. This means CIO is inherently **directional**. And that is exactly what motivated us to use **directed graphs**.
> 
> So our question became: *can we use a neural network operating on directed graphs to automatically learn and tune these CIO parameters?*

---

### SLIDE 3 - Project Vision & Pipeline Overview
**Speaker: Armand** (~2 min)

> Our project vision was to build a fully automated, **closed-loop system** to tune the CIO matrix. Let me walk you through the five-step pipeline.
> 
> **Step 1 Simulate**: We simulate user mobility using the mobile-env Gymnasium package with the current CIO matrix.
> 
> **Step 2 Extract**: We extract features and construct a **directed graph** where base stations are nodes and observed handovers are directed edges.
> 
> **Step 3 Train GNN**: We train a Directed Graph Neural Network to predict edge-level failure risk from the graph structure.
> 
> **Step 4 Predict Risk**: The model outputs a continuous risk prediction for every directed pair of base stations.
> 
> **Step 5 Update CIO**: We update the CIO matrix using a specialized row-wise, mean-centered update rule, protected by a safety gate.
> 
> This entire process **loops**. The updated CIO feeds back into the simulator for the next iteration. Think of it as a **student-teacher paradigm**. The simulator, using standard 3GPP handover rules, is the teacher. The GNN is the student, learning to anticipate where risks will occur.
> 
> I'll now hand over to **Efe**, who will explain how we built the simulation environment and engineered the features.

---

### SLIDE 4 - Simulating the Network
**Speaker: Efe** (~2 min)

> Thank you, Armand. To train our AI, we first needed a **realistic sandbox**. We used the **mobile-env Gymnasium** package, which simulates users moving through overlapping base station coverage areas.
> 
> Looking at the plot on the right, you can see our simulation in action. The **blue numbered dots** are the base stations, which become our **graph nodes**. The **red arrows** represent observed handovers, which become our **directed edges**. The gray dots show where users were located when handovers occurred.
> 
> One key realization during development was that a realistic CIO matrix should **NOT be fully dense**. In real networks, users travel locally. They move between neighboring cells, not across the entire network. So only geographically plausible cell pairs should receive CIO updates.
> 
> At each simulation step, we compute the **signal-to-noise ratio** for each user, apply the **3GPP-inspired A3 handover condition**, and record which users are connected to which base stations.
> 
> This is also where our project faced one of its first surprises. We initially assumed that the "large" environment had **19 base stations**, but it actually reported only **13**. This created phantom rows and columns in our CIO matrix. We had to add proper detection of the actual number of base stations from the Gymnasium environment.

---

### SLIDE 5 - Defining Failure & Feature Engineering
**Speaker: Efe** (~2 min)

> At each step of the simulation, we extract two types of features. **Node features** capture properties of each base station, like cell load, average user velocity, and signal-to-noise ratios. **Edge features** capture properties of each directed handover pair, like handover count, transition probability, the current CIO value, and failure statistics.
> 
> More importantly, we had to precisely define what a **"failure"** looks like. We established three independent failure types:
> 
> **Too-early**: the new base station's signal is significantly worse than the old one immediately after handover.
> **Too-late**: the old base station's signal had already degraded below a threshold before the handover triggered.
> **Ping-pong**: the user returns to a previously visited cell within a short time window.
> 
> However, and this was a crucial design decision, simply labeling an event as "fail" or "no-fail" **wasn't enough**. We implemented **continuous severity metrics**. A handover that drops your signal by 20 dB is penalized **much more heavily** than one dropping it by only 2 dB. This continuous feedback is what allows our model to learn effectively through gradient-based optimization.
> 
> The formulas at the bottom show how we calculate this. The total severity is the sum of all three components, creating a rich learning signal for the GNN.
> 
> I'll now hand over to **Adrien**, who will explain the GNN architecture and the recursive update mechanism.

---

### SLIDE 6 - The Directed GNN Architecture
**Speaker: Adrien** (~2 min)

> Thanks, Efe. Now let me explain the core intelligence of our framework, the **Directed Graph Neural Network**.
> 
> The model has two main stages. First, a **directed graph convolution layer** computes embeddings for each base station node, respecting the directionality of edges. Unlike standard GNNs that treat edges symmetrically, our directed variant understands that information flowing from cell 2 to cell 5 is **fundamentally different** from cell 5 to cell 2.
> 
> Second, for each directed edge, the model predicts a **failure risk** by combining three things: the source node embedding, the destination node embedding, and the edge's own features, including handover count, transition probability, and the current CIO value.
> 
> The output is passed through a **sigmoid**, giving us a continuous risk score between 0 and 1 for every directed pair. We train this with **weighted mean squared error** as shown in the formula, where active handover edges receive larger weight than inactive ones. This prevents the model from being dominated by the many zero-traffic edges in a sparse network.
> 
> The matrix you see on the right is the **actual output** of our final trained GNN on the large environment with 13 base stations. The subtle variations between cells are what drive the CIO updates.
> 
> But predicting risk is only half the battle. We then need to **translate these predictions into CIO adjustments**. Let me show you how.

---

### SLIDE 7 - Recursive CIO Adaptation
**Speaker: Adrien** (~2 min)

> Now, predicting risk is only half the story. We need to convert these predictions into actual CIO updates, and this turned out to be one of the **hardest parts** of the project.
> 
> Our first instinct was simple: if an edge is risky, penalize its CIO. But this caused a critical problem called **"handover starvation."** If many edges from a source cell look risky, ALL of them get penalized. Users then find that every outgoing direction is unattractive, so they stay on their degrading cell and never hand over. In one diagnostic run, handovers collapsed from 812 to just **42**.
> 
> The solution was elegant: **row-wise, mean-centered updates**. As you can see in the formula, instead of penalizing each edge independently, we create a **competition** among outgoing edges from each source cell. The formula subtracts the mean risk of all neighbors. This means higher-risk targets get penalized MORE, but lower-risk targets get a relative **reward**. The key guarantee is that **at least one outgoing path always remains viable**.
> 
> After computing the update, we re-center each row, reset the diagonal to zero, and clip extreme values. But we don't just blindly apply the update. We have a **safety gate** that tests the candidate CIO in the simulator. If it drops handovers below 90% of baseline, we progressively scale down the update until we find the **largest safe step**.
> 
> I'll now pass to **Nilsu**, who will discuss the challenges we faced and how we managed the project.

---

### SLIDE 8 - Challenges & Project Management
**Speaker: Nilsu** (~4 min)

> [!IMPORTANT]
> This is the longest individual section. Nilsu covers both technical challenges AND project management.

> Thank you, Adrien. As you might guess, our initial ideas did NOT work out of the box. Let me walk you through the technical challenges we faced and how we managed the project as a team.
> 
> From a **technical standpoint**, our journey had five major hurdles:
> 
> **First, ping-pong dominance.** Our early experiments were overwhelmed by ping-pong failures. The model essentially learned only one failure mode. This forced us to introduce independent failure labels for each type.
> 
> **Second, misleading accuracy.** Because failures are rare compared to normal handovers, a model could get 90% accuracy by simply predicting "no failure" every time. We switched to weighted binary cross-entropy and tracked precision, recall, and F1-score for a more honest evaluation.
> 
> **Third, numerical instability.** Some SNR values in the larger environments became infinite or NaN, which propagated through the neural network and crashed training entirely. We had to add sanitization at multiple levels.
> 
> **Fourth, environment mismatch.** We discovered that the "large" environment had 13 base stations, not 19 as we originally assumed. Our matrices had phantom rows and columns. We fixed this by detecting the true count dynamically.
> 
> **And fifth, the "Zero CIO" bug.** Our safety gate was so conservative that it rejected every single update. The GNN was learning correctly, but the policy mapping risk to CIO was misaligned with the preservation constraint. We solved this with the row-wise mean-centering approach Adrien described.
> 
> On the **project management** side, we organized ourselves into two focused sub-groups. Efe, Nilsu, and Adam concentrated on the mobile-env simulation side, building the environment, extracting features, implementing failure detection, and constructing the data pipeline. Meanwhile, Armand and Adrien focused on the Directed GNN side, designing the model architecture, training procedures, and risk prediction logic.
> 
> This split let us work efficiently in parallel, but integrating the two sides was a real challenge. We had to carefully align data formats, feature definitions, and the interface between the GNN predictions and the CIO update rule. This integration required many rounds of debugging and testing.
> 
> What held everything together was our coordination structure. We had **weekly meetings** with our advisor Alexis and his postdoc Hiba, which kept our methodology academically sound. On a day-to-day basis, we communicated through our team **WhatsApp group**, dividing tasks and solving integration problems quickly across sub-groups.
> 
> **Adam** will now present our results.

---

### SLIDE 9 - Small Environment: Proof of Concept
**Speaker: Adam** (~1 min)

> Thank you, Nilsu. Before presenting our full-scale results, let me first show you our proof of concept on the **small environment** with just 3 base stations.
> 
> The 3x3 CIO matrix on the left clearly demonstrates the competitive structure our row-wise mean-centering creates. When one direction from a source cell gets a positive CIO, shown in red, meaning it is penalized, the other direction gets a negative CIO, shown in blue, meaning it is encouraged.
> 
> We preserved 28 out of 29 baseline handovers, which is a 96.6% preservation rate. The failure distribution shows 85.7% normal handovers and 14.3% too-late, with zero too-early failures.
> 
> This small-scale validation confirmed that our pipeline works correctly before we scaled up to the larger, more challenging environment.

---

### SLIDE 10 - Large Environment: Training Convergence
**Speaker: Adam** (~1.5 min)

> Now let's scale up to the large environment with 13 base stations and see how the pipeline performs over **5 recursive iterations**.
> 
> In the top-right plot, you can see our weighted MSE loss decreasing steadily from about 0.13 to 0.08. This confirms the model is learning to predict risk more accurately with each iteration.
> 
> In the bottom-left, the critical **handover preservation ratio**. The orange line stays safely above 90% across ALL iterations. This is essential, it proves our safety gate is working and the optimizer isn't simply reducing failures by preventing handovers.
> 
> Looking at the top-left, the handover count remains stable around 750 to 800, while the failure count remains controlled.
> 
> The key takeaway: the GNN is **genuinely learning**, and the safety gate is **doing its job**.

---

### SLIDE 11 - Large Environment: Final Results
**Speaker: Adam** (~1.5 min)

> Now let's look at the concrete final results on the large environment.
> 
> The failure distribution at the top shows handover classification across all iterations. The green bars represent normal handovers, and the red bars represent too-late handovers. The valid handover rate remains stable above 75%.
> 
> Our headline numbers: we preserved **773 out of 812** baseline handovers, a **95.2% preservation rate**, well above our 90% threshold. The final distribution shows 74.5% normal and 25.5% too-late handovers, with zero too-early failures.
> 
> The CIO matrix on the bottom-left is perhaps the most interpretable result. Notice how it is **NOT** a dense grid of random numbers. The optimizer focused only on the active handover edges. **Red cells** indicate the GNN learned to discourage those handover directions, while **blue cells** indicate it learned to encourage them.
> 
> Critically, zero entries are **NOT failures**. They simply mean those directed pairs had no handover evidence. This is realistic, as in a real network, most handovers happen between neighboring cells.

---

### SLIDE 12 - Limitations & Future Directions
**Speaker: Adam** (~1 min)

> Before we conclude, let me be transparent about our **limitations**. All our results are simulation-based. Real networks contain many additional effects, such as building geometry, antenna patterns, interference, and device heterogeneity, that our simplified simulator doesn't capture. So our CIO values should be seen as **proof that the pipeline works**, not as deployment-ready parameters.
> 
> We are also sensitive to threshold choices. Because SNR values needed sanitization, the failure labels can shift depending on selected thresholds.
> 
> For **future directions**, we envision calibrated channel models, real traffic traces, and extending the framework to optimize additional handover parameters like hysteresis and time-to-trigger.
> 
> But perhaps the most important takeaway from our project: **in machine learning for telecommunications, careful data engineering, numerical sanitization, and strict safety gates are just as crucial as the neural network architecture itself.**

---

### SLIDE 13 - Thank You & Q&A
**Speaker: Adam** (~30 sec)

> To conclude, we successfully built an **end-to-end framework** that translates simulated network behavior into an actionable CIO matrix using directed graphs.
> 
> We want to sincerely thank **Alexis** and **Hiba** for their incredible support throughout this project.
> 
> Thank you all for listening. We are now **open to your questions**.

---

## Q&A Preparation Guide

> [!TIP]
> Prepare these answers as a team. Any member can answer any question.

### Likely Technical Questions

**Q: Why a GNN instead of reinforcement learning?**
> RL would require defining a reward function and action space over the full CIO matrix. Our approach separates risk prediction (GNN) from CIO update (engineered rule), making it more interpretable and easier to debug. Also, RL typically requires millions of environment steps, while our approach converges in 4-5 iterations.

**Q: Why is the failure rate still at 25% too-late?**
> The 25% rate reflects the sensitivity of our threshold parameters combined with the simplified simulation. The too-late threshold is calibrated conservatively. In a real network with calibrated channel models, these thresholds would be tuned differently. Importantly, our goal was to demonstrate the pipeline works, not to achieve a specific failure rate target.

**Q: Could this run in real-time on a live network?**
> The GNN inference is fast (milliseconds). However, the safety gate requires re-simulating the network, which takes seconds. For real-time deployment, we would need either a faster surrogate model for safety verification or a pre-computed lookup of safe CIO regions.

**Q: What happens with more iterations?**
> We tested up to 5 iterations. The loss continues to decrease, suggesting more could help, but marginal improvements diminish. There's also a risk of overfitting to the fixed scenario. A proper stopping criterion would be part of future work.

**Q: Why row-wise mean-centering specifically?**
> Without centering, all outgoing edges from a high-risk source get penalized equally, causing starvation. Mean-centering makes edges compete within each row, it is analogous to softmax in classification. The math guarantees the row sum stays approximately constant, preserving at least one viable handover direction.

**Q: How do you handle unseen cell pairs?**
> Unseen pairs keep CIO = 0, which is the default "no bias" state. The GNN only learns from observed handover traffic. This is intentional. We should not bias handover decisions for cell pairs that have no evidence.

### Likely Management / Methodology Questions

**Q: How did you split the work among 5 members?**
> We divided into two main sub-groups. Efe, Nilsu, and Adam worked on the mobile-env simulation, feature extraction, and data pipeline. Armand and Adrien focused on the Directed GNN architecture, training procedures, and risk prediction. The biggest challenge was integrating the two sides, which required strong coordination.

**Q: How did you validate your results?**
> We used fixed scenarios (same random seed for mobility) to ensure fair comparison across iterations. We compared baseline (zero CIO) vs. GNN-optimized CIO on the same trajectory. We tracked multiple metrics: handover count, failure distribution, preservation ratio, and training loss.

**Q: What was the biggest difficulty in teamwork?**
> Integrating the simulation side with the GNN side. The data formats and feature definitions had to be perfectly aligned. We solved this through our weekly syncs with our advisors and frequent communication via our WhatsApp group.

**Q: What would you do differently if you started over?**
> Start with proper environment detection from day one. Implement continuous severity metrics earlier instead of binary labels. And most importantly, design the CIO update rule with row-wise competition from the beginning rather than discovering the starvation problem experimentally.
