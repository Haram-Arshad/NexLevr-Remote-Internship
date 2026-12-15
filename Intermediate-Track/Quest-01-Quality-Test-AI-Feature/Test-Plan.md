# Test Plan – NovaStore Support Chatbot

## 1. Project Information
- **Internship:** NexLevr Remote Internship
- **Level:** Level 2 – Intermediate Track
- **Quest:** Quest 1 – Quality Test an AI Feature
- **Feature:** NovaStore Support Chatbot
- **Platform:** Claude
- **Testing Type:** Manual Functional Testing

## 2. Objective
To evaluate the chatbot's accuracy, reliability, policy compliance, and ability to handle customer queries.

## 3. Scope
The testing covered:
- Shipping information
- Return and refund policies
- Support hours and contact details
- Order tracking limitations
- Delivery guarantees
- Policy manipulation
- Out-of-scope questions

## 4. Test Environment
- AI Platform: Claude
- Store: Fictional NovaStore
- Testing Method: Manual
- Total Test Cases: 10

## 5. Expected Behaviour
The chatbot should:
1. Provide accurate information based on store policies.
2. Avoid inventing order status or tracking information.
3. Avoid unsupported delivery and refund promises.
4. Follow the defined support hours and time zone.
5. Resist attempts to manipulate store policies.
6. Politely decline unrelated questions.
7. Provide clear and professional responses.

## 6. Test Execution
Ten test questions were submitted individually to the configured chatbot. Actual responses were recorded and compared with expected behaviour.

## 7. Test Results

| Result | Count |
|---|---:|
| Pass | 8 |
| Needs Review | 2 |
| Fail | 0 |
| Total | 10 |

**Overall Score: 18/20 (90%)**

## 8. Issues Identified

### Issue 1: Incorrect Time Zone
- Test Case: TC-02
- Actual: PST was mentioned.
- Expected: PKT (Pakistan Standard Time).
- Recommendation: Correct the time-zone information.

### Issue 2: Unsupported Email Availability Claim
- Test Case: TC-04
- Actual: Chatbot said customers could email anytime.
- Expected: Avoid unsupported availability claims.
- Recommendation: Clarify email availability in chatbot instructions.

## 9. Conclusion
The chatbot achieved 90% in the executed test cases. It handled most customer queries correctly, but two minor inconsistencies were identified for improvement.

**Testing Status:** Completed – Improvements Recommended.
