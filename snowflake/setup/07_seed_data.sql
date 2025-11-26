-- ============================================
-- AutoVault - Seed Data
-- Reference Data for Stations, Suppliers, Parts
-- ============================================

USE SCHEMA AUTOVAULT.RAW_VAULT;

-- ============================================
-- SEED ASSEMBLY STATIONS
-- ============================================

-- Insert Hub records for stations
INSERT INTO HUB_STATION (STATION_HK, STATION_CODE, LOAD_DTS, RECORD_SOURCE) VALUES
    (MD5('CHASSIS'), 'CHASSIS', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('POWER'), 'POWER', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('BODY'), 'BODY', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('PAINT'), 'PAINT', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('INTERIOR'), 'INTERIOR', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('ELECTRIC'), 'ELECTRIC', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('FINAL'), 'FINAL', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('QC'), 'QC', CURRENT_TIMESTAMP(), 'SEED_DATA');

-- Insert Satellite records for stations
INSERT INTO SAT_STATION (STATION_HK, LOAD_DTS, RECORD_SOURCE, HASH_DIFF, NAME, DESCRIPTION, SEQUENCE_ORDER, CYCLE_TIME_MIN) VALUES
    (MD5('CHASSIS'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('CHASSIS_SAT'), 'Frame Assembly', 'Vehicle frame and structural components', 1, 45),
    (MD5('POWER'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('POWER_SAT'), 'Powertrain Install', 'Engine/motor and transmission installation', 2, 60),
    (MD5('BODY'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('BODY_SAT'), 'Body Panel Mount', 'Exterior body panels and doors', 3, 40),
    (MD5('PAINT'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('PAINT_SAT'), 'Paint Application', 'Paint booth - primer, color, clear coat', 4, 90),
    (MD5('INTERIOR'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('INTERIOR_SAT'), 'Interior Installation', 'Dashboard, seats, trim, carpet', 5, 55),
    (MD5('ELECTRIC'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('ELECTRIC_SAT'), 'Electrical Systems', 'Wiring harness, electronics, sensors', 6, 50),
    (MD5('FINAL'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('FINAL_SAT'), 'Final Assembly', 'Wheels, fluids, final components', 7, 35),
    (MD5('QC'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('QC_SAT'), 'Quality Control', '147-point inspection and testing', 8, 30);

-- ============================================
-- SEED SUPPLIERS
-- ============================================

INSERT INTO HUB_SUPPLIER (SUPPLIER_HK, SUPPLIER_ID, LOAD_DTS, RECORD_SOURCE) VALUES
    (MD5('SUP001'), 'SUP001', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('SUP002'), 'SUP002', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('SUP003'), 'SUP003', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('SUP004'), 'SUP004', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('SUP005'), 'SUP005', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('SUP006'), 'SUP006', CURRENT_TIMESTAMP(), 'SEED_DATA');

INSERT INTO SAT_SUPPLIER (SUPPLIER_HK, LOAD_DTS, RECORD_SOURCE, HASH_DIFF, NAME, COUNTRY, RATING, AVG_LEAD_TIME_DAYS) VALUES
    (MD5('SUP001'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('SUP001_SAT'), 'AutoFrame Industries', 'USA', 4.8, 3),
    (MD5('SUP002'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('SUP002_SAT'), 'PowerTech Motors', 'Germany', 4.9, 5),
    (MD5('SUP003'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('SUP003_SAT'), 'BodyWorks Ltd', 'Japan', 4.7, 4),
    (MD5('SUP004'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('SUP004_SAT'), 'ColorMaster Paints', 'USA', 4.6, 2),
    (MD5('SUP005'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('SUP005_SAT'), 'Interior Solutions', 'Mexico', 4.5, 3),
    (MD5('SUP006'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('SUP006_SAT'), 'ElectroParts Inc', 'South Korea', 4.8, 4);

-- ============================================
-- SEED PARTS
-- ============================================

INSERT INTO HUB_PART (PART_HK, PART_NUMBER, LOAD_DTS, RECORD_SOURCE) VALUES
    (MD5('chassis_frame'), 'chassis_frame', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('suspension_front'), 'suspension_front', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('suspension_rear'), 'suspension_rear', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('engine_v6'), 'engine_v6', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('engine_v8'), 'engine_v8', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('transmission_auto'), 'transmission_auto', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('body_doors'), 'body_doors', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('body_hood'), 'body_hood', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('body_trunk'), 'body_trunk', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('paint_primer'), 'paint_primer', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('paint_color'), 'paint_color', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('paint_clear'), 'paint_clear', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('seats_standard'), 'seats_standard', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('dashboard'), 'dashboard', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('carpet'), 'carpet', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('wiring_main'), 'wiring_main', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('battery'), 'battery', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('ecu'), 'ecu', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('wheels_standard'), 'wheels_standard', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('fluids'), 'fluids', CURRENT_TIMESTAMP(), 'SEED_DATA');

INSERT INTO SAT_PART (PART_HK, LOAD_DTS, RECORD_SOURCE, HASH_DIFF, NAME, DESCRIPTION, CATEGORY, UNIT_COST, WEIGHT_KG) VALUES
    (MD5('chassis_frame'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('chassis_frame_SAT'), 'Chassis Frame', 'Main vehicle frame structure', 'CHASSIS', 2500.00, 350.00),
    (MD5('suspension_front'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('suspension_front_SAT'), 'Front Suspension Assembly', 'Front wheel suspension system', 'CHASSIS', 800.00, 45.00),
    (MD5('suspension_rear'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('suspension_rear_SAT'), 'Rear Suspension Assembly', 'Rear wheel suspension system', 'CHASSIS', 750.00, 40.00),
    (MD5('engine_v6'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('engine_v6_SAT'), 'V6 Engine', '3.5L V6 gasoline engine', 'POWER', 4500.00, 180.00),
    (MD5('engine_v8'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('engine_v8_SAT'), 'V8 Engine', '5.0L V8 high-performance engine', 'POWER', 6500.00, 220.00),
    (MD5('transmission_auto'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('transmission_auto_SAT'), 'Automatic Transmission', '8-speed automatic transmission', 'POWER', 2200.00, 85.00),
    (MD5('body_doors'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('body_doors_SAT'), 'Door Assembly Set', 'Complete door set with hardware', 'BODY', 1800.00, 120.00),
    (MD5('body_hood'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('body_hood_SAT'), 'Hood Panel', 'Front hood panel with hinges', 'BODY', 450.00, 25.00),
    (MD5('body_trunk'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('body_trunk_SAT'), 'Trunk/Tailgate', 'Rear trunk or tailgate assembly', 'BODY', 550.00, 30.00),
    (MD5('paint_primer'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('paint_primer_SAT'), 'Primer Coat', 'Anti-corrosion primer coating', 'PAINT', 150.00, 2.00),
    (MD5('paint_color'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('paint_color_SAT'), 'Color Coat', 'Main color paint layer', 'PAINT', 300.00, 3.00),
    (MD5('paint_clear'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('paint_clear_SAT'), 'Clear Coat', 'Protective clear coat finish', 'PAINT', 200.00, 2.00),
    (MD5('seats_standard'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('seats_standard_SAT'), 'Standard Seat Set', 'Front and rear seat assembly', 'INTERIOR', 1200.00, 80.00),
    (MD5('dashboard'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('dashboard_SAT'), 'Dashboard Assembly', 'Complete dashboard with gauges', 'INTERIOR', 900.00, 35.00),
    (MD5('carpet'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('carpet_SAT'), 'Floor Carpet Set', 'Floor carpeting and mats', 'INTERIOR', 350.00, 15.00),
    (MD5('wiring_main'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('wiring_main_SAT'), 'Main Wiring Harness', 'Primary electrical wiring', 'ELECTRIC', 650.00, 25.00),
    (MD5('battery'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('battery_SAT'), 'Vehicle Battery', '12V automotive battery', 'ELECTRIC', 250.00, 20.00),
    (MD5('ecu'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('ecu_SAT'), 'Engine Control Unit', 'Electronic engine management', 'ELECTRIC', 800.00, 2.00),
    (MD5('wheels_standard'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('wheels_standard_SAT'), 'Standard Wheel Set', '18-inch alloy wheels with tires', 'FINAL', 1600.00, 80.00),
    (MD5('fluids'), CURRENT_TIMESTAMP(), 'SEED_DATA', MD5('fluids_SAT'), 'Fluid Package', 'Oil, coolant, brake fluid, etc.', 'FINAL', 150.00, 30.00);

-- ============================================
-- SEED PART-SUPPLIER RELATIONSHIPS
-- ============================================

INSERT INTO LINK_PART_SUPPLIER (PART_SUPPLIER_LK, PART_HK, SUPPLIER_HK, LOAD_DTS, RECORD_SOURCE) VALUES
    (MD5('chassis_frame_SUP001'), MD5('chassis_frame'), MD5('SUP001'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('suspension_front_SUP001'), MD5('suspension_front'), MD5('SUP001'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('suspension_rear_SUP001'), MD5('suspension_rear'), MD5('SUP001'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('engine_v6_SUP002'), MD5('engine_v6'), MD5('SUP002'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('engine_v8_SUP002'), MD5('engine_v8'), MD5('SUP002'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('transmission_auto_SUP002'), MD5('transmission_auto'), MD5('SUP002'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('body_doors_SUP003'), MD5('body_doors'), MD5('SUP003'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('body_hood_SUP003'), MD5('body_hood'), MD5('SUP003'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('body_trunk_SUP003'), MD5('body_trunk'), MD5('SUP003'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('paint_primer_SUP004'), MD5('paint_primer'), MD5('SUP004'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('paint_color_SUP004'), MD5('paint_color'), MD5('SUP004'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('paint_clear_SUP004'), MD5('paint_clear'), MD5('SUP004'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('seats_standard_SUP005'), MD5('seats_standard'), MD5('SUP005'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('dashboard_SUP005'), MD5('dashboard'), MD5('SUP005'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('carpet_SUP005'), MD5('carpet'), MD5('SUP005'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('wiring_main_SUP006'), MD5('wiring_main'), MD5('SUP006'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('battery_SUP006'), MD5('battery'), MD5('SUP006'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('ecu_SUP006'), MD5('ecu'), MD5('SUP006'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('wheels_standard_SUP001'), MD5('wheels_standard'), MD5('SUP001'), CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('fluids_SUP004'), MD5('fluids'), MD5('SUP004'), CURRENT_TIMESTAMP(), 'SEED_DATA');
