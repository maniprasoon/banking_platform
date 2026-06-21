# Architecture & Design

The platform uses a Layered Architecture inspired by Clean Architecture principles.

## Layers

1. **API Layer (`app/api`)**: FastAPI routers and endpoints. Handles HTTP requests, responses, and authorization (simulated). Calls the Service Layer.
2. **Service Layer (`app/services`)**: Contains the core business logic orchestration. Coordinates between Repositories and Engines.
3. **Engines (`app/engines`)**: Contains complex, domain-specific logic that doesn't fit neatly into a single service, such as the `FraudEngine` (rule evaluation) and `RiskEngine`.
4. **Domain Layer (`app/domain`)**: Core business concepts, Enums, and Exceptions.
5. **Repository Layer (`app/repositories`)**: Abstracts data access. The rest of the application does not know about SQLAlchemy.
6. **Infrastructure (`app/infrastructure`, `app/models`)**: Database connections, SQLAlchemy ORM models.

## Double-Entry Bookkeeping Simulation
Transactions are processed as a single unit of work. When a transfer occurs, the Service layer ensures both the source account is debited and the destination account is credited before marking the transaction as `COMPLETED`. If any validation or fraud check fails, the transaction is marked `FAILED` and an exception is raised, causing the API layer to rollback the database transaction.

## Fraud Engine
The Fraud Engine iterates over a list of `FraudRule` objects. Each rule evaluates the transaction context and returns a tuple `(is_triggered, risk_score, reason)`. The Engine aggregates these scores. If the score exceeds a threshold, a `FraudAlert` is generated and the transaction may be blocked.

## Audit System
Every mutating action (CREATE, UPDATE, DELETE, TRANSACT, FREEZE) triggers a call to the `AuditService`, capturing the `ActionType`, `EntityType`, correlation IDs, and JSON snapshots of the state before and after the action.
