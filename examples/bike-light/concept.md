# Own-brand rear light "R1": concept

Owner: Mara (owner of the Kettenblatt bike shops) · Team: Ben (workshop lead), Aylin (freelance
electronics developer) · Status: decision on the mould · Last update: 2026-11-27

## Why

Kettenblatt has three shops in one German city. Rear lights are what we sell most at the counter
in autumn: about 1,400 per year across all brands, at 19 € on average. Customers keep coming
back with the same complaints: the light slips on the seat post, the rubber strap tears after a
winter, and many lights still charge with micro-USB. We want our own rear light with a proper
clamp and USB-C.

## Goals

- On sale on 1 March 2027, at the start of the season.
- 1,000 lights sold in the first year, at 29 €.
- Unit cost below 9 € for a batch of 1,000.

## Product

- **Housing:** two injection-moulded parts (red polycarbonate lens, ABS back), welded
  ultrasonically, with a rubber cap over the USB-C port. Target: rain-proof (IPX4).
- **Electronics:** one circuit board with 5 red LEDs, a microcontroller, a charging IC and one
  button. Lithium-polymer cell with 500 mAh.
- **Modes:** steady, flash, eco. Runtime target: 10 hours steady, 30 hours flash.
- **Mount:** a clamp for seat posts from 27.2 to 31.6 mm, and an adapter for luggage racks.
- **Charging:** USB-C, about 2 hours.
- Sold in our three shops and in our web shop, in Germany only at first.

## Where we are

- Aylin built 5 prototypes with a 3D-printed housing. Ben and two customers rode them for three
  weeks in October and November. Feedback: brightness is good, the clamp holds, the button is
  hard to press with gloves.
- Measured on the prototype: 62 mA in steady mode, 21 mA on average in flash mode, 0.3 mA when
  switched off.
- The printed housing is not rain-proof. The seal is designed for the moulded parts (the weld
  seam and the rubber cap).

## Costs

- **Injection mould** (aluminium, two cavities, good for about 10,000 shots): 9,800 €. Quote from
  a toolmaker in our region, valid until 12 December. Six weeks until the first samples.
  Changes to the mould after the order are charged by the hour.
- **Per light, for 1,000 pieces:** assembled circuit board 4.10 €, battery 1.30 €, housing parts
  0.85 €, clamp, rubber parts and packaging 1.20 €, welding and final assembly 0.90 €. Total
  8.35 €.
- **Development:** 3,500 € for Aylin to finish the electronics and the firmware.
- **CE:** Aylin prepares the declaration of conformity. EMC test at a lab: 1,900 €.

## Timeline

- By 12 December: order the mould.
- January: final circuit board; order 1,000 assembled boards (five weeks delivery).
- End of January: first moulded samples; water test and test rides.
- February: assembly and packaging in our workshop.
- 1 March: on sale.

## Open points

- The button: Aylin suggests a larger rubber button. That changes the back part of the housing.
- The battery comes from one online distributor. We have not looked for a second source yet.
