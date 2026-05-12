# Auto Add Users To Channels - Odoo Module

## Overview

This custom Odoo module automatically adds all existing users to a newly created channel.

In standard Odoo workflow, users usually need to be added manually to channels one by one. This module simplifies that process by handling it automatically whenever a new channel is created.

The goal of this module is to reduce repetitive manual work and make internal communication setup faster for organizations using multiple users and channels.

---

## Features

- Automatically adds all users to newly created channels
- Reduces manual channel management
- Helps maintain communication consistency across teams
- Lightweight and easy to integrate

---

## Use Case

Suppose an organization creates:
- Announcement channels
- Department channels
- Team discussion channels

Instead of manually selecting and adding users every time, this module automatically includes all users in the channel during creation.

This is useful for:
- HR communication
- Company-wide announcements
- Team collaboration
- Internal notification systems

---

## Technical Details

### Built Using
- Odoo
- Python
- XML

### Main Logic
The module overrides the channel creation flow and automatically assigns all existing users to the created channel.

---

## Installation

1. Copy the module into the `custom_addons` directory
2. Restart Odoo server
3. Update Apps List
4. Install the module from Apps menu

---

## Module Structure

```text
auto_add_users_to_channels/
├── models/
├── __init__.py
├── __manifest__.py
└── .gitignore
