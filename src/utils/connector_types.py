"""
Connector Types for Americord Products
Defines all available connector/end types for power cords
"""

END_1 = [
    # NEMA Plugs (North American)
    "1-15P",
    "5-15P",
    "5-15PH",
    "5-15PCL",
    "PB",
    "5-20P",
    "6-15P",
    "6-20P",
    "L5-15P",
    "L5-20P",
    "L6-20P",
    "L6-30P",
    "L14-20P",
    "L14-30P",
    "5-15P GFCI",
    # IEC Plugs
    "C14",
    "C16",
    "C20",
    "C6",
    "C8",
    "N/A"
]

END_2 = [
    # NEMA Receptacles (North American)
    "1-15R",
    "5-15R",
    "5-20R",
    "6-15R",
    "6-20R",
    "L5-15R",
    "L5-20R",
    "L6-20R",
    "L6-30R",
    "L14-20R",
    "L14-30R",
    # IEC Receptacles/Inlets
    "C13",
    "C15",
    "C19",
    "C5",
    "C7",
    # Special Ends
    "TT",
    "N/A",
]

# Wire Gauge Types
WIRE_GAUGES = [
    "18/3",    # 18 AWG, 3 conductor
    "16/3",    # 16 AWG, 3 conductor
    "14/3",    # 14 AWG, 3 conductor
    "12/3",    # 12 AWG, 3 conductor
    "10/3",    # 10 AWG, 3 conductor
    "18/2",    # 18 AWG, 2 conductor
    "16/2",    # 16 AWG, 2 conductor
    "14/2",    # 14 AWG, 2 conductor
    "12/2",    # 12 AWG, 2 conductor
]

# Cable Types
CABLE_TYPES = [
    "SJT",     # Junior service thermoplastic
    "SJTO",    # Oil resistant
    "SJTW",    # Weather resistant
    "SJTOW",   # Oil and weather resistant
    "SVT",     # Vacuum service thermoplastic
    "SVTO",    # Vacuum service oil resistant
    "SPT-2",   # Parallel thermoplastic
    "SPT-3",   # Parallel thermoplastic heavy duty
]

