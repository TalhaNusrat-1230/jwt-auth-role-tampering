# JWT Authentication Bypass via Role Tampering

## Overview
This project demonstrates a real-world JWT authorization vulnerability where a client-side role claim was trusted without signature verification, leading to privilege escalation.

The vulnerability was exploited and then fully remediated using industry-standard AppSec controls.

## Tech Stack
- Python (Flask)
- JWT (PyJWT)
- PowerShell (testing)
- GitHub

## Vulnerability Summary
The application trusted client-controlled JWT claims (`role`) without validating the token signature.  
This allowed an authenticated user to modify their role from `user` to `admin` and gain unauthorized access.

## Attack Demonstration
1. User logs in and receives a JWT
2. Token payload is decoded
3. `role` claim is modified from `user` → `admin`
4. Modified token is sent to `/admin`
5. Server grants admin access

Screenshots are available in the `/screenshots` directory.

## Impact
- Privilege escalation
- Unauthorized admin access
- Full application compromise

## Remediation
- Enforced JWT signature verification
- Algorithm pinning (HS256)
- Short-lived tokens
- Environment-based secret management
- Proper authorization checks

## Proof of Fix
- User token → Access denied
- Tampered token → Invalid
- Legit admin token → Access granted

## Documentation
Detailed explanation is available here:  
📄 `docs/JWT_Role_Tampering_Explanation.docx`

## Key Learning
Never trust JWT claims unless the signature is verified.  
Authorization must always be enforced server-side.
