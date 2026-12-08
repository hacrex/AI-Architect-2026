# Day 01 — Foundations for AI Architecture

## 📚 Day Overview

| Attribute | Value |
|-----------|-------|
| **Estimated Time** | 60-90 minutes |
| **Prerequisites** | Basic Python, HTTP concepts, cloud/infrastructure fundamentals |
| **Learning Objectives** | By the end of today, you will be able to: <br>1. Explain what an AI Architect does vs. an AI Engineer <br>2. Ask the 5 key architecture questions (Problem → Requirements → Options → Failure → Success) <br>3. Describe the 8-layer AI Architecture Stack <br>4. Identify failure domains in AI systems <br>5. Apply loose coupling via model gateway abstraction |

**Knowledge Check** (5 questions — answer before moving to exercises):
1. What is the primary difference between an AI Engineer and an AI Architect?
2. What are the 5 questions every architect should ask?
3. Name the 8 layers of the AI Architecture Stack.
4. Why should you design the failure path, not just the happy path?
5. What does loose coupling mean in the context of model providers?

**Discussion Prompts**:
- If you had to build an AI system today, which layer of the stack would you understand least? What's your plan to close that gap?
- When is it appropriate to skip the Model Gateway and call an LLM provider directly?

---

Welcome to Day 1 of the 12-Day AI Architect 2026 series.

Today is deliberately different from a typical AI tutorial.

---

## Table of Contents

1. [What Is an AI Architect?](#1-what-is-an-ai-architect)
2. [The Five Questions Every Architect Should Ask](#2-the-five-questions-every-architect-should-ask)
3. [The AI Architecture Stack](#3-the-ai-architecture-stack)
4. [Traditional Architecture vs AI Architecture](#4-traditional-architecture-vs-ai-architecture)
5. [The Architect's Core Vocabulary](#5-the-architects-core-vocabulary)
6. [Start Thinking in Failure Domains](#6-start-thinking-in-failure-domains)
7. [Loose Coupling](#7-loose-coupling)
8. [What You Should Learn Today](#8-what-you-should-learn-today)
9. [Key Takeaways](#9-key-takeaways)

> **Sample App**: See `sample-app/` for a working implementation of the Enterprise AI Knowledge Assistant.

We are not going to start with prompts, LangChain, RAG, or agents.

We start with the most important skill:

**Learning to think like an architect.**

The source roadmap makes this distinction clearly: an architect is responsible for the end-to-end system, its trade-offs, scalability, reliability, risk, technology choices, and business value—not simply implementation.

For your Cloud & Platform background, this is especially important. You already have a strong infrastructure foundation, so today we will focus on connecting that engineering mindset to AI architecture rather than spending hours relearning basic Linux, networking, containers, or cloud concepts.

---

## 1. What Is an AI Architect?

A useful way to think about the difference:

```
Engineer
"How do I implement this component?"

Senior Engineer
"How do I implement this component reliably?"

AI Architect
"What should the complete system look like, why should it be designed
this way, what are the alternatives, what can fail, how will it scale,
what will it cost, and what business outcome will it produce?"
```

That last part is the shift we are training throughout these 12 days.

An AI Architect sits at the intersection of:

```
                 AI / ML
                    │
                    │
       Data ────────┼──────── Cloud
                    │
                    │
       Security ────┼──── Infrastructure
                    │
                    │
        Business ───┼──── Architecture
                    │
                    │
               AI ARCHITECT
```

---

## 2. The Five Questions Every Architect Should Ask

Whenever someone proposes an AI solution, don't immediately ask:

> "Which LLM should we use?"

Start with these:

### Question 1: What problem are we solving?

- Is AI actually required?
- Could deterministic software solve it?
- Could a smaller ML model solve it?
- Could search solve it?

### Question 2: What does the system need to do?

Define:
- Functional requirements
- Latency requirements
- Availability
- Security
- Data requirements
- Scale
- User expectations

### Question 3: What are the architectural options?

For example:

| Option A | Option B | Option C |
|----------|----------|----------|
| Managed LLM API | Self-hosted open-weight model | Hybrid architecture |

### Question 4: What can fail?

Think about:
- model failure
- database failure
- network failure
- provider outage
- GPU exhaustion
- bad data
- malicious input
- tool failure
- dependency failure

### Question 5: What does success look like?

Technical success isn't enough. Define:
- cost
- latency
- accuracy
- reliability
- adoption
- automation
- revenue
- operational savings

The source roadmap specifically emphasizes defining measurable outcomes before deployment rather than treating business value as an afterthought.

---

## 3. The AI Architecture Stack

Before learning individual technologies, understand the layers.

```
┌───────────────────────────────────────┐
│           Business Layer              │
│ ROI • KPIs • Users • Compliance       │
├───────────────────────────────────────┤
│         Application Layer             │
│ Web • Mobile • APIs • Workflows       │
├───────────────────────────────────────┤
│          AI Application Layer         │
│ RAG • Agents • Tools • Memory         │
├───────────────────────────────────────┤
│             Model Layer               │
│ LLM • ML • Embeddings • Vision        │
├───────────────────────────────────────┤
│             Data Layer                │
│ DB • Vector DB • Lake • Streaming     │
├───────────────────────────────────────┤
│          AI Platform Layer            │
│ MLOps • Evaluation • Model Registry   │
├───────────────────────────────────────┤
│        Infrastructure Layer           │
│ K8s • GPU • Compute • Network • IaC   │
├───────────────────────────────────────┤
│      Cross-Cutting Architecture       │
│ Security • Governance • Observability │
│ Reliability • FinOps                  │
└───────────────────────────────────────┘
```

This is the mental model we will build throughout the next 12 days.

---

## 4. Traditional Architecture vs AI Architecture

You already know traditional distributed systems. AI adds another dimension.

### Traditional system

```
Request
   ↓
Service
   ↓
Database
   ↓
Response
```

### AI system

```
Request
   ↓
API Gateway
   ↓
AI Application
   ↓
 ┌───────────────┐
 │ RAG           │
 │ Agent         │
 │ Tools         │
 │ Memory        │
 └───────┬───────┘
         ↓
    Model Gateway
         ↓
 ┌───────┴────────┐
 │                │
LLM API      Self-hosted LLM
 │                │
 └───────┬────────┘
         ↓
      Response
```

And now you have additional architectural problems:
- nondeterministic output
- variable inference latency
- token costs
- hallucinations
- prompt injection
- model version changes
- context limits
- retrieval quality
- model provider dependency

This is why AI Architecture isn't simply traditional architecture with an LLM added.

---

## 5. The Architect's Core Vocabulary

You should become comfortable with these terms.

### Functional Requirements

What should the system do?

> Example: The system should answer employee questions using company documentation.

### Non-Functional Requirements

How well should it do it?

> Example: 99.9% availability, <2 second initial response, 10,000 users, encrypted data, auditability

### Scalability

Can the system handle increasing workload?

```
100 users
    ↓
1,000 users
    ↓
10,000 users
    ↓
100,000 users
```

### Reliability

Does it continue working when components fail?

### Availability

Can users access it when needed?

### Latency

How quickly does it respond?

AI introduces another important metric:

### Time to First Token

For streaming LLM responses, users may care more about how quickly the response starts than when the entire response finishes.

---

## 6. Start Thinking in Failure Domains

One of the most important architectural habits is asking:

> "Where can this system fail?"

Consider:

```
User
    ↓
API Gateway
    ↓
AI Service
    ↓
Model Provider
    ↓
Vector DB
    ↓
Database
```

Now imagine:

- **Model provider fails** → What happens?
- **Vector database fails** → What happens?
- **API rate limit is reached** → What happens?
- **Database is slow** → What happens?
- **GPU cluster is exhausted** → What happens?
- **Network becomes unavailable** → What happens?

**An architect doesn't simply design the happy path. An architect designs the failure path.**

---

## 7. Loose Coupling

This is especially important for AI.

### Don't build:

```
Application
    ↓
Hard-coded OpenAI dependency
```

### Think:

```
Application
     ↓
  AI Gateway
     ↓
 ┌───┼────────┐
 ↓   ↓        ↓
LLM1 LLM2    LLM3
```

Now you can potentially change providers without rewriting the entire application.

The source roadmap identifies loose coupling as an important architectural discipline because models and providers will continue changing.

---

## 8. What You Should Learn Today

By the end of Day 01, you should understand:

```
AI Architect
     │
     ├── Understands AI
     ├── Understands Data
     ├── Understands Infrastructure
     ├── Understands Distributed Systems
     ├── Understands Security
     ├── Understands Reliability
     ├── Understands Cost
     ├── Understands Governance
     └── Understands Business
```

And most importantly:

**An AI Architect is a decision maker, not a technology collector.**

---

## 9. Key Takeaways

```
┌─────────────────────────────────────────────────────────────────┐
│                     DAY 01 KEY TAKEAWAYS                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1. AI Architect = System thinker + Decision maker              │
│                                                                 │
│  2. Start with 5 questions: Problem → Requirements → Options    │
│     → Failure → Success                                         │
│                                                                 │
│  3. The AI Architecture Stack: Business → Application →         │
│     AI App → Model → Data → Platform → Infrastructure          │
│                                                                 │
│  4. AI systems add: nondeterminism, token costs, hallucinations │
│                                                                 │
│  5. Always design the failure path, not just the happy path     │
│                                                                 │
│  6. Loose coupling = Model Gateway abstraction                  │
│                                                                 │
│  7. An architect is a decision maker, not a technology collector│
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## ✅ Knowledge Check Answers

1. **AI Engineer vs AI Architect**: An Engineer asks "How do I implement this component?" An Architect asks "What should the complete system look like, why this design, what are alternatives, what can fail, how will it scale, what will it cost, what business outcome?"
2. **5 Questions**: What problem are we solving? What are the requirements? What are the options? What can fail? How do we measure success?
3. **8 Layers**: Business → Application → AI App → Model → Data → Platform → Infrastructure → Security/Governance (cross-cutting)
4. **Failure Path**: Systems fail in production. Designing only the happy path means unhandled failures become outages. Architects plan for degradation, fallback, and recovery.
5. **Loose Coupling**: Components interact through well-defined interfaces with minimal dependencies. For models, this means using a Model Gateway abstraction so you can switch providers without rewriting the application.

## 💬 Discussion Prompts (with guidance)

- **If you had to build an AI system today, which layer of the stack would you understand least?** There's no wrong answer — identify your gap and pick one resource from `docs/further-reading.md` to close it.
- **When is it appropriate to skip the Model Gateway?** Only for single-provider, single-model prototypes with no cost sensitivity. Production systems almost always benefit from provider abstraction.

## ⏰ Time-Boxed Milestones (60-90 minutes total)

| Time | Activity |
|------|----------|
| 0-10 min | Read Day Overview and Learning Objectives |
| 10-30 min | Read sections 1-5 (Architect mindset, 5 questions, Stack, Traditional vs AI, Vocabulary) |
| 30-40 min | Complete Knowledge Check (self-assess) |
| 40-60 min | Read sections 6-7 (Failure domains, Loose coupling) |
| 60-75 min | Review Key Takeaways |
| 75-90 min | Move to `exercise.md` and start Artifact 0 (run sample app) |

> **Next**: See Day 02 (`02-ai-ml/`) to understand AI/ML fundamentals that influence architecture decisions.
