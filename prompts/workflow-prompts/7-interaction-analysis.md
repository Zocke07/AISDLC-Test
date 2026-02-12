# 7. Frontend-Backend Interaction Analysis

## When to Use

Use when SRD documents have defined APIs but lack clear frontend-backend collaboration flows. This workflow focuses on analyzing business processes, designing API call sequences, frontend state management, and exception handling mechanisms to resolve issues like unclear interaction timing and ambiguous call orders.

**Applicable Scenarios:**
- ✅ Suitable for complex web applications, multi-step business processes, SPAs with complex state management
- ✅ When frontend-backend separated architecture encounters collaboration difficulties
- ✅ Need to clarify API call order, dependencies, and parallel strategies
- ❌ Not suitable for pure backend services or systems without frontend interaction

## Quick Template

```
As a professional System Designer (SD) and frontend-backend development team, please perform frontend-backend interaction analysis on my project to supplement the SRD document.

- **SRD Document**: [SRD document path or content]
- **Analysis Focus**: [Core business process to analyze, e.g., shopping cart checkout flow]
- **Tech Stack**: [Frontend: React+Redux, Backend: Node.js]
- **Pain Points**: [Describe current issues, e.g., frontend unsure about API call order]
- **Requirements**: Please generate Mermaid sequence diagrams, API call timing, and state management strategies for this flow, and update to SRD.
```

## Complete Example

```
As a professional System Designer (SD) and frontend-backend development team, I need to perform frontend-backend interaction analysis on the e-commerce platform's shopping cart system to address current development pain points.

**Project Path**: `/project/ecommerce-platform`

**Related Documents**:
- **SRD**: `/docs/srd/SRD_ShoppingCart.md`
- **FRD**: `/docs/frd/FRD_ShoppingCart.md`
- **API**: `/docs/srd/api/API_Cart_*.md`

**Analysis Focus**:
- **Shopping Cart State Sync**: Real-time updates for adding items, removing items, quantity changes.
- **Checkout Flow**: Complete interaction sequence from shopping cart to order generation.
- **Inventory Check**: Real-time inventory check and conflict handling.

**Tech Stack**:
- **Frontend**: React + Redux Toolkit
- **Backend**: Node.js + Express

**Pain Points**:
- Frontend unsure when to trigger backend price calculation after modifying shopping cart.
- API call order during checkout is complex, prone to race conditions.
- Error handling and user experience inconsistent when inventory is insufficient.

**Requirements**:
Please execute frontend-backend interaction analysis, focusing on updating `SRD_ShoppingCart.md`, adding clear Mermaid sequence diagrams, API call timing, frontend state management strategies (including optimistic updates), and exception handling mechanisms.
```

## Output Description

This workflow aims to enhance the SRD, making it a clear collaboration blueprint shared by frontend and backend teams.

### You Will Receive:

-   **Enhanced SRD Document**: New "Frontend-Backend Interaction Flow" section added to original SRD, containing:

    -   **Mermaid Sequence Diagrams**
        -   Clearly show interaction sequence between User, Frontend, Backend, Database
        -   Mark synchronous and asynchronous calls
        -   Highlight key decision points and branch flows

    -   **API Call Timing**
        -   Detailed explanation of API call order and dependencies
        -   Mark which APIs can be called in parallel
        -   Define timeout and retry strategies

    -   **Frontend State Management Strategy**
        -   Suggested Redux/Vuex/Pinia state structure
        -   State sync mechanisms (optimistic updates vs pessimistic updates)
        -   Local caching strategies
        -   Offline handling solutions (if applicable)

    -   **Exception Handling Mechanisms**
        -   Network exceptions (timeout, connection failed)
        -   Business exceptions (insufficient inventory, insufficient permissions)
        -   System exceptions (500 errors, service degradation)
        -   User experience design (error prompts, retry buttons, fallback solutions)

### Example: Shopping Cart Checkout Sequence Diagram

```mermaid
sequenceDiagram
    participant User as User
    participant FE as Frontend
    participant API as Backend API
    participant DB as Database

    User->>FE: Click "Checkout"
    FE->>API: POST /api/cart/checkout
    API->>DB: Check Inventory
    alt Sufficient Inventory
        DB-->>API: Inventory OK
        API->>DB: Create Order
        DB-->>API: Order ID
        API-->>FE: 200 OK {orderId}
        FE->>User: Redirect to Payment Page
    else Insufficient Inventory
        DB-->>API: Insufficient Inventory
        API-->>FE: 400 Bad Request
        FE->>User: Display Error Message
    end
```

### Collaboration Value

-   **Frontend Developers**: Clearly know when to call which API and how to handle responses
-   **Backend Developers**: Understand frontend's expected behavior, design more user-friendly APIs
-   **Testers**: Design integration test cases based on sequence diagrams
-   **Project Managers**: Grasp implementation details of complex flows, more accurately assess risks

---

**Return to** [START.md](../START.md) for the complete usage guide
