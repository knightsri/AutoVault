# Demo Mode Guide

## Overview

AutoVault's demo mode walks through a complete vehicle order lifecycle in 16 steps, teaching Data Vault 2.0 concepts along the way.

## Demo Flow

```mermaid
stateDiagram-v2
    [*] --> Intro
    Intro --> CustomerArrives
    CustomerArrives --> SelectModel
    SelectModel --> ChooseColor
    ChooseColor --> AddOptions
    AddOptions --> ReviewConfig
    ReviewConfig --> PlaceOrder
    PlaceOrder --> BOMExplosion
    BOMExplosion --> BuildStarts
    BuildStarts --> AssemblyProgress
    AssemblyProgress --> PaintShop
    PaintShop --> InteriorInstall
    InteriorInstall --> QualityCheck
    QualityCheck --> ReadyToShip
    ReadyToShip --> Delivery
    Delivery --> Confirmed
    Confirmed --> [*]

    Confirmed --> Intro: Loop Mode
```

## Step-by-Step Guide

### Step 1: Introduction (8 sec)

**Narration**: Welcome to AutoVault - watch Data Vault 2.0 in action as we build a car from order to delivery.

**Data Vault Insight**: Data Vault separates business keys (Hubs), relationships (Links), and descriptive data (Satellites) for maximum flexibility.

**Tables Updated**: None

---

### Step 2: Customer Arrives (6 sec)

**Narration**: Meet Sarah Chen. She's ready to configure her dream car.

**Data Vault Insight**: HUB_CUSTOMER stores her unique ID. SAT_CUSTOMER captures her details - and will track any changes over time.

**Tables Updated**: HUB_CUSTOMER, SAT_CUSTOMER

```mermaid
flowchart LR
    subgraph Created
        HC[HUB_CUSTOMER<br/>customer_id: CUST-2025-001]
        SC[SAT_CUSTOMER<br/>Sarah Chen<br/>sarah.chen@email.com]
    end
    HC --> SC
```

---

### Step 3: Select Model (6 sec)

**Narration**: Sarah chooses a Luxury SUV - perfect for her family adventures.

**Data Vault Insight**: The model selection is just data - it won't create records until she places the order.

**Tables Updated**: None (configuration only)

---

### Step 4: Choose Color (5 sec)

**Narration**: Ocean Blue catches her eye - a premium color with excellent resale value.

**Data Vault Insight**: Configuration choices will be stored as JSON in SAT_VEHICLE.options - flexible schema within structured vault.

**Tables Updated**: None (configuration only)

---

### Step 5: Add Options (6 sec)

**Narration**: Technology Package and Leather Interior complete her perfect build.

**Data Vault Insight**: Each option affects the Bill of Materials - more parts, more assembly steps, more satellite records.

**Tables Updated**: None (configuration only)

---

### Step 6: Review Configuration (5 sec)

**Narration**: Total price: $67,400. Estimated build time: 8 days.

**Data Vault Insight**: Pricing logic lives in the Information Mart - Raw Vault stores facts, marts calculate insights.

**Tables Updated**: None

---

### Step 7: Place Order (6 sec)

**Narration**: Order confirmed! VIN 1AV2B3C4D5E6F7G8H assigned.

**Data Vault Insight**: Three Hubs populated: HUB_ORDER, HUB_VEHICLE, HUB_CUSTOMER. LINK_ORDER connects them. Satellites capture initial state.

**Tables Updated**: HUB_VEHICLE, HUB_ORDER, SAT_VEHICLE, SAT_ORDER, LINK_ORDER

```mermaid
flowchart TB
    HC[HUB_CUSTOMER] --> LO[LINK_ORDER]
    HV[HUB_VEHICLE] --> LO
    HO[HUB_ORDER] --> LO

    HV --> SV[SAT_VEHICLE<br/>status: ORDERED]
    HO --> SO[SAT_ORDER<br/>status: CONFIRMED]
```

---

### Step 8: BOM Explosion (7 sec)

**Narration**: The system identifies 87 parts needed across 8 assembly stations.

**Data Vault Insight**: LINK_BOM connects HUB_VEHICLE to each HUB_PART. This is Data Vault handling many-to-many relationships elegantly.

**Tables Updated**: LINK_BOM, SAT_LINK_BOM

```mermaid
flowchart LR
    HV[HUB_VEHICLE] --> LB1[LINK_BOM]
    HV --> LB2[LINK_BOM]
    HV --> LB3[LINK_BOM ...]

    HP1[HUB_PART<br/>chassis_frame] --> LB1
    HP2[HUB_PART<br/>engine_v6] --> LB2
    HP3[HUB_PART<br/>...87 parts] --> LB3
```

---

### Step 9: Build Starts (5 sec)

**Narration**: Production begins! The chassis enters Station 1.

**Data Vault Insight**: LINK_ASSEMBLY created with vehicle + station + timestamp. SAT_LINK_ASSEMBLY will track duration and results.

**Tables Updated**: LINK_ASSEMBLY, SAT_LINK_ASSEMBLY, SAT_VEHICLE

---

### Step 10: Assembly Progress (10 sec)

**Narration**: Watch the vehicle move through each station - chassis, powertrain, body, paint...

**Data Vault Insight**: Each station completion creates a new LINK_ASSEMBLY record. Time-variant history preserved automatically.

**Tables Updated**: LINK_ASSEMBLY, SAT_LINK_ASSEMBLY

```mermaid
gantt
    title Assembly Progress
    dateFormat HH:mm
    section Stations
    CHASSIS    :done, s1, 09:00, 45m
    POWER      :done, s2, after s1, 60m
    BODY       :done, s3, after s2, 40m
    PAINT      :active, s4, after s3, 90m
```

---

### Step 11: Paint Shop (6 sec)

**Narration**: Ocean Blue applied in the paint booth - 3 coats for that perfect finish.

**Data Vault Insight**: SAT_LINK_ASSEMBLY captures paint batch number, booth temp, cure time - full traceability.

**Tables Updated**: LINK_ASSEMBLY, SAT_LINK_ASSEMBLY

---

### Step 12: Interior Install (6 sec)

**Narration**: Leather seats, tech dashboard, premium audio - Sarah's options come to life.

**Data Vault Insight**: Option packages trigger specific LINK_BOM entries - the vault tracks exactly which parts went into her vehicle.

**Tables Updated**: LINK_ASSEMBLY, SAT_LINK_ASSEMBLY

---

### Step 13: Quality Check (6 sec)

**Narration**: Final inspection: 147-point checklist completed. Result: PASSED.

**Data Vault Insight**: SAT_LINK_ASSEMBLY for QC station stores all inspection results - audit trail forever preserved.

**Tables Updated**: LINK_ASSEMBLY, SAT_LINK_ASSEMBLY, SAT_VEHICLE

---

### Step 14: Ready to Ship (5 sec)

**Narration**: Vehicle complete! Status updated to READY_FOR_DELIVERY.

**Data Vault Insight**: SAT_VEHICLE gets a new record with updated status. Old record preserved - we can query any point in time.

**Tables Updated**: SAT_VEHICLE, SAT_ORDER

---

### Step 15: Delivery (7 sec)

**Narration**: Shipped via AutoVault Express. Tracking: AVX-2025-88421.

**Data Vault Insight**: LINK_DELIVERY created. SAT_LINK_DELIVERY captures carrier, tracking, ship date.

**Tables Updated**: LINK_DELIVERY, SAT_LINK_DELIVERY, SAT_ORDER

---

### Step 16: Confirmed (8 sec)

**Narration**: Sarah signs for her new SUV. Order complete!

**Data Vault Insight**: SAT_LINK_DELIVERY updated with delivery timestamp and signature. The complete history lives in the vault forever.

**Tables Updated**: SAT_LINK_DELIVERY, SAT_ORDER, SAT_VEHICLE

## Record Count Progression

```mermaid
xychart-beta
    title "Data Vault Records by Step"
    x-axis [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    y-axis "Record Count" 0 --> 250
    bar [34, 36, 36, 36, 36, 36, 42, 216, 220, 226, 228, 232, 236, 238, 242, 246]
```

## Demo Controls

| Control | Key | Action |
|---------|-----|--------|
| Play/Pause | Space | Toggle auto-advance |
| Next Step | → | Advance one step |
| Previous | ← | Go back one step |
| Speed Up | + | Increase speed |
| Slow Down | - | Decrease speed |
| Restart | R | Return to step 1 |
| Jump | 1-9 | Jump to step N |

## Running the Demo

```bash
# Standard demo mode
streamlit run app/main.py -- --mode demo

# Auto-play demo
streamlit run app/main.py -- --mode demo --auto-play

# Auto-play with looping
streamlit run app/main.py -- --mode demo --auto-play --loop
```
