# Mortgage Fraud Analytics Architecture

```mermaid
flowchart TD
    A[Loan Origination / Credit Bureau / Payroll / Tax / Bank / Property Data] --> B[Data Ingestion]
    B --> C[Data Normalization & Enrichment]
    C --> D[OCR & Document Intelligence]
    C --> E[Income Consistency Analytics]
    C --> F[Occupancy & Geospatial Analytics]
    C --> G[Borrower Behavior Analytics]
    C --> H[Mortgage Entity Graph]
    D --> I[ML Fraud Risk Scoring Engine]
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J[Explainability Layer]
    I --> K{Underwriting Decision Engine}
    K -->|Low Risk| L[Proceed with Underwriting]
    K -->|Medium Risk| M[Request Additional Verification]
    K -->|High Risk| N[Enhanced Review / Suspend]
    J --> N
    N --> O[Fraud Investigation Case Management]
    I --> P[Monitoring & Drift Detection]
    P --> Q[Governance, Compliance & Audit Logs]
```

## Architecture Description
The platform ingests loan application data, borrower documents, credit bureau records, payroll verification, tax verification, banking records, property records, and third-party risk intelligence.

Document intelligence extracts and evaluates pay stubs, W-2 forms, tax returns, bank statements, employment verification documents, and property records. Income analytics compares declared income against payroll, tax, bank, and employment signals. Occupancy analytics evaluates property-use risk using geospatial, mailing address, utility, rental listing, and borrower behavior indicators.

Graph analytics identifies suspicious connections among borrowers, brokers, employers, properties, addresses, phones, bank accounts, and loan applications. The ML scoring layer produces fraud probability and reason codes to support underwriting decisions.
