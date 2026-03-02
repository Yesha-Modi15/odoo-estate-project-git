#  Estate Property (Odoo 18)

[![Odoo Version](https://img.shields.io/badge/Odoo-18.0-875A7B.svg?style=flat)](https://www.odoo.com)
[![Documentation](https://img.shields.io/badge/docs-odoo--18-875A7B.svg?style=flat&colorA=8F8F8F)](https://www.odoo.com/documentation/18.0)
[![Help](https://img.shields.io/badge/help-odoo--forum-875A7B.svg?style=flat&colorA=8F8F8F)](https://www.odoo.com/forum/help-1)
[![License](https://img.shields.io/badge/license-LGPL--3-blue.svg?style=flat)](https://www.gnu.org/licenses/lgpl-3.0.en.html)
[![Status](https://img.shields.io/badge/status-stable-success.svg?style=flat)]()

A custom Odoo 18 Community application consisting of two integrated modules for managing real estate properties, offers,
pricing, tags, availability, and automatic invoice generation.

Built to integrate seamlessly with the full suite of [Odoo Business Apps](https://www.odoo.com/).

---

##  Contents

- [Module Overview](#-module-overview)
- [Module Structure](#-module-structure)
- [Installation](#-installation)
- [Usage Flow](#-usage-flow)
- [Security](#-security)
- [Development Resources](#-development-resources)
- [Contributing](#-contributing)
- [License](#-license)

---

## Module Overview

## Estate Property

Core module to manage:

- Property Listings
- Property Types
- Property Tags
- Buyer Offers
- Property Status (New / Offer Received / Sold / Cancelled)

### Key Features

- Create and manage property listings
- Define property types (Apartment, Villa, Office, etc.)
- Add multiple tags to properties
- Register and track buyer offers
- Accept or reject offers
- Automatic status update when sold
- Role-based access control

---

##  Estate Account
Extension module that connects property sales to Odoo Community Invoicing.

###  Important

This project uses **Odoo Community Edition**.

The module depends only on the standard `account` (Invoicing) module available in Community.

### Key Features

- Automatically creates a **Customer Invoice**
- Uses Odoo Community `account.move`
- Links property sale to invoice record
- Tracks payment status

##  Module Structure

```bash
custom_addons/
│
├── estate/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── estate_property_offer.py
│   │   ├── estate_property_tag.py
│   │   ├── estate_property_type.py
│   │   └── inherited_res_users.py
│   │
│   ├── security/
│   │   └── ir.model.access.csv
│   │
│   ├── views/
│   │   ├── estate_action.xml
│   │   ├── estate_menu.xml
│   │   ├── estate_property_offer.xml
│   │   ├── estate_property_tag.xml
│   │   ├── estate_property_type.xml
│   │   ├── estate_view.xml
│   │   ├── res_users_views.xml
│   │   └── task1_views.xml
│   │
│   ├── __init__.py
│   └── __manifest__.py
│
└── estate_account/
    ├── models/
    │   ├── __init__.py
    │   └── estate_account_property.py
    │
    ├── security/
    ├── views/
    │   ├── estate_account_property_view.xml
    │   └── task2_views.xml
    │
    ├── __init__.py
    └── __manifest__.py
   
```
---

##  Installation

To install this module:

1. Place both modules inside your Odoo `custom_addons` directory.
2. Restart the Odoo server.
3. Activate Developer Mode.
4. Go to **Apps → Update Apps List**.
5. Install modules in the following order:
   - Estate
   - Invoicing (`account`)
   - Estate Account
---

##  Usage Flow
````
Create Property
      ↓
Create Offers
      ↓
Receive Offers
      ↓
Accept Offer 
      ↓
Property State → Offer Accepted
      ↓
Click Sold
      ↓
Invoice Created
````
---

##  Security

Access rules are defined in:

```
security/ir.model.access.csv
```
---

##  Development Resources

- Odoo 18 Documentation:  
  https://www.odoo.com/documentation/18.0


- Odoo eLearning Platform:  
  https://www.odoo.com/slides

---

##  Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Submit a Pull Request.

Please follow Odoo coding standards and best practices.

---

##  Author

**Yesha**

---

##  License

This module is licensed under the **LGPL-3 License**.
