# ---------- Constants ----------
WATER_DENSITY = 998.2                     # kg/m^3
WATER_DYNAMIC_VISCOSITY = 0.0010016       # Pa·s (Pascal seconds)

# ---------- Function: pressure_loss_from_fittings ----------
def pressure_loss_from_fittings(fluid_velocity, quantity_fittings):
    """
    Compute pressure loss (kPa) from pipe fittings (e.g., 45° or 90° bends).

    Formula:
        P = -(0.04 * WATER_DENSITY * v^2 * n) / 2000
    where:
        v = fluid_velocity (m/s)
        n = quantity_fittings
        P = pressure loss in kilopascals
    """
    P = -(0.04 * WATER_DENSITY * (fluid_velocity ** 2) * quantity_fittings) / 2000
    return P


# ---------- Function: reynolds_number ----------
def reynolds_number(hydraulic_diameter, fluid_velocity):
    """
    Compute the Reynolds number for a pipe with water flowing through it.

    Formula:
        R = (rho * d * v) / mu
    where:
        rho = WATER_DENSITY (kg/m^3)
        d = hydraulic_diameter (m)
        v = fluid_velocity (m/s)
        mu = WATER_DYNAMIC_VISCOSITY (Pa·s)
    """
    rho = WATER_DENSITY
    mu = WATER_DYNAMIC_VISCOSITY
    return (rho * hydraulic_diameter * fluid_velocity) / mu
