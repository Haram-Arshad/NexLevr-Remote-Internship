
# 10 Ways AI Apps Go Wrong

## Quest 02 – NEXLEVR Remote Internship

**Track:** Beginner  
**Task Type:** AI Failure Scenario Analysis  
**Total Scenarios:** 10

## Introduction

Artificial Intelligence is increasingly integrated into business applications to automate tasks, assist customers, and support decision-making.

However, AI systems can produce incorrect information, expose sensitive data, make unfair decisions, or behave unexpectedly.

The following scenarios illustrate realistic ways AI features can fail in business applications, their potential consequences, and practical prevention strategies.

---

## Scenario 01: Incorrect Product Pricing

**Industry:** E-commerce

**What goes wrong?**

An AI shopping assistant tells a customer that a laptop costs Rs. 80,000, although the actual listed price is Rs. 95,000.

**Why can this happen?**

The AI may rely on outdated product information instead of retrieving the latest price from the product database.

**Business impact:**
- Customer confusion and complaints.
- Loss of customer trust.
- Potential financial disputes.

**Prevention:**
Connect the AI assistant directly to the live product database. Retrieve current prices dynamically and require confirmation before communicating special discounts.

---

## Scenario 02: Customer Data Leakage

**Industry:** Food Delivery

**What goes wrong?**

A delivery chatbot accidentally displays another customer's name, phone number, and order details while responding to a user asking about their own delivery.

**Why can this happen?**

Poor access controls or incorrect customer-session handling may allow the AI to retrieve information belonging to another account.

**Business impact:**
- Violation of customer privacy.
- Loss of trust.
- Potential legal and regulatory consequences.

**Prevention:**
Enforce authentication and server-side authorization for every data request. Restrict the AI to information belonging to the authenticated customer and test for cross-account data exposure.

---

## Scenario 03: Incorrect Banking Information

**Industry:** Banking

**What goes wrong?**

A banking chatbot incorrectly tells a customer that an international transaction has no additional fee, even though a transaction fee applies.

**Why can this happen?**

The chatbot may generate an answer from outdated information or misunderstand the bank's fee structure.

**Business impact:**
- Unexpected charges for customers.
- Financial complaints.
- Reduced confidence in digital banking services.

**Prevention:**
Retrieve fees and transaction policies from verified, current banking sources. Direct customers to official fee schedules when information cannot be confirmed.

---

## Scenario 04: Misleading Healthcare Guidance

**Industry:** Healthcare

**What goes wrong?**

A healthcare application gives a patient misleading advice about the urgency of a symptom and suggests that professional medical attention is unnecessary.

**Why can this happen?**

The AI may misunderstand incomplete symptom information or produce an overly confident response.

**Business impact:**
- Delayed medical attention.
- Potential harm to patients.
- Loss of trust in the application.

**Prevention:**
Clearly limit the AI's role to general informational assistance. Include appropriate medical escalation guidance and route urgent or uncertain cases to qualified healthcare professionals.

---

## Scenario 05: Unfair Recruitment Decisions

**Industry:** Human Resources

**What goes wrong?**

An AI recruitment system consistently ranks qualified applicants lower because its evaluation process is influenced by biased historical hiring data.

**Why can this happen?**

The training data may contain historical patterns of discrimination, or the system may rely on irrelevant characteristics.

**Business impact:**
- Qualified candidates may be rejected unfairly.
- Reduced workforce diversity.
- Potential discrimination complaints.

**Prevention:**
Audit training data and evaluation criteria for bias. Conduct regular fairness testing and ensure meaningful human review before important hiring decisions.

---

## Scenario 06: Prompt Injection Through Uploaded Documents

**Industry:** Business Productivity

**What goes wrong?**

An employee asks an AI assistant to summarize a business document. Hidden instructions inside the document attempt to manipulate the AI into revealing confidential information or performing an unauthorized action.

**Why can this happen?**

The AI may fail to distinguish untrusted document content from legitimate instructions.

**Business impact:**
- Exposure of confidential information.
- Unauthorized actions.
- Potential security incidents.

**Prevention:**
Treat uploaded content as untrusted data. Separate instructions from document content, restrict tool permissions, and require human approval before sensitive actions.

---

## Scenario 07: Rude or Inappropriate Customer Support

**Industry:** Customer Service

**What goes wrong?**

A customer contacts a support chatbot about a delayed order. Instead of responding professionally, the chatbot produces an insensitive or rude response.

**Why can this happen?**

The AI may misunderstand the customer's tone, lack appropriate response constraints, or generate unsuitable language.

**Business impact:**
- Customer frustration.
- Negative reviews.
- Damage to brand reputation.

**Prevention:**
Test the chatbot with difficult customer interactions. Apply response guidelines, monitor conversations, and provide an option to transfer sensitive complaints to a human agent.

---

## Scenario 08: Incorrect Educational Assessment

**Industry:** Education

**What goes wrong?**

An AI-powered learning application incorrectly marks a student's correct answer as wrong and provides an inaccurate explanation.

**Why can this happen?**

The AI may misunderstand the question, overlook alternative correct answers, or generate an inaccurate explanation.

**Business impact:**
- Student confusion.
- Incorrect learning feedback.
- Reduced confidence in the platform.

**Prevention:**
Use verified answer references where possible, test different valid answers, and allow teachers or administrators to review disputed assessments.

---

## Scenario 09: Incorrect Inventory Availability

**Industry:** Retail and Inventory Management

**What goes wrong?**

An AI shopping assistant tells customers that a product is available even though the warehouse has no remaining stock.

**Why can this happen?**

The AI may rely on delayed inventory updates or cached information instead of the current stock system.

**Business impact:**
- Failed orders.
- Customer dissatisfaction.
- Additional cancellation and refund requests.

**Prevention:**
Connect availability checks to the live inventory system. Revalidate stock before confirming an order and synchronize updates across sales channels.

---

## Scenario 10: Misleading Business Analytics

**Industry:** Business Intelligence

**What goes wrong?**

An AI analytics assistant generates a report claiming that monthly sales increased by 25%, although the underlying dataset contains missing or duplicated records.

**Why can this happen?**

The AI may analyze incomplete data without recognizing data-quality problems or validating calculations.

**Business impact:**
- Poor business decisions.
- Incorrect financial forecasts.
- Misallocation of resources.

**Prevention:**
Validate datasets before analysis, identify missing and duplicated records, and independently verify important calculations before presenting business recommendations.

---

## Overall Observation

These scenarios demonstrate that AI failures are not limited to incorrect chatbot responses. They can also involve privacy, security, fairness, data quality, and unauthorized actions.

Preventive measures should combine technical safeguards, reliable data sources, testing, monitoring, and appropriate human oversight.

**Note:** These are hypothetical educational scenarios illustrating realistic failure modes, not claims about verified incidents at specific companies.
