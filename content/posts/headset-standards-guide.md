---
title: "Headset Standards Explained: ZS, IS, EC and How to Read a Headset Code"
date: 2026-12-15T01:00:00-08:00
description: "How to find the right headset for your frame: what ZS, IS and EC mean, how to read codes like ZS44/28.6 | ZS56/40, tapered vs straight steerers, integrated cable routing and cutting a carbon steerer."
slug: headset-standards-guide
categories: ["Bike Builds"]
tags: ["Headsets", "Bike Building", "Forks", "Compatibility"]
cover:
  image: "/images/headset-hero.webp"
  alt: "Chris King headset laid out: GripLock top cap, upper and lower bearings, crown race and compression bolt"
  caption: "A Chris King headset, taken apart. Photo: Mizubikes"
  relative: false
draft: false
---

The headset is the part nobody thinks about until the frameset shows up without one, or with one that doesn't fit the fork you bought. Headsets also got a lot more complicated once frames started routing hoses and wires through them. The good news is that almost every headset is described by one short code. Once you can read it, buying the right one is easy. This is part of my [bike building series](/bike-building/).

**Quick answer:** Look up your frame's headset code (it looks like `ZS44/28.6 | ZS56/40`). The upper half is the top of the head tube and the lower half is the bottom. The two letters are the type (ZS, IS or EC), the next number is the bore or bearing seat in the frame, and the number after the slash is the steerer or crown race size of the fork. Buy a headset with the same code. If your frame routes cables through the headset, you'll probably need the frame maker's own headset or a specific integrated-routing one.

{{< youtube i6ymCQREbs8 >}}

## The three types

**EC, external cup.** The cups press into the head tube and sit outside it, so you can see them above and below the frame. This is the classic headset, common on older frames and some steel and titanium bikes.

**ZS, zero stack.** The cups press into the head tube but sit inside it, so there's almost nothing visible above or below. The head tube has to be a bit wider to hold the cups.

**IS, integrated.** There are no cups. The bearing drops straight into a machined or molded seat in the frame. Most carbon road, gravel and mountain frames use this, because it's light and keeps the front end tidy. The catch is the bearing angle. IS bearings come in different contact angles (45° and 36° are the common ones), and the wrong angle will fit but won't seat properly. Get the angle from the frame spec, not by eye.

## How to read the code

The Standardized Headset Identification System (SHIS) writes the upper and lower halves separately, like this:

`ZS44/28.6 | ZS56/40`

- **ZS44** means a zero-stack upper cup in a 44mm head tube bore.
- **/28.6** is the steerer diameter the upper bearing fits: 28.6mm is 1-1/8".
- **ZS56** means a zero-stack lower cup in a 56mm bore.
- **/40** is the crown race seat on the fork: 40mm means a tapered 1.5" fork.

An integrated frame might read `IS42/28.6 | IS52/40`. That's a 42mm upper bearing seat and a 52mm lower one, with a tapered fork.

If you don't have the code, measure. With the old headset out, measure the head tube bore at each end with calipers. Then measure the fork's crown race seat. Roughly, 44mm and 56mm bores are ZS. Bearing seats around 42mm and 52mm with an angled ledge are IS.

## Tapered vs straight steerers

Almost every modern fork is tapered, 1-1/8" at the top and 1.5" at the crown. That's the `/28.6` on the upper half and `/40` on the lower. Older forks are straight 1-1/8" all the way down, with a 30mm crown race.

You can usually put a straight fork in a tapered frame with a reducer crown race and the right lower cup. You can't go the other way and put a tapered fork in a straight head tube. Check this first if you're swapping a fork onto an older frame.

## Integrated cable routing

This is where most of the new confusion comes from. Lots of road and gravel frames now run the brake hoses, and sometimes Di2 wires, through the upper headset and down beside the steerer. That needs three things to work together:

- an upper headset bearing or cover with a cable entry,
- spacers that are split or shaped to go around the hoses,
- often a steerer that's D-shaped or has a flat to make room.

Some of this is standardized: FSA's ACR system and Ritchey's Switch and Logic-E parts work on a range of frames. But many brands use their own top covers and spacers, and the frameset comes with them. If you buy a used frame, make sure those parts come with it. They're the expensive, hard-to-find bits.

On my [Factor Ostro VAM](/posts/factor-ostro-vam-v2-build/), the Tavelo Avro one-piece bar and stem routes everything internally. I designed and 3D printed a custom headset spacer to match it.

## Cutting a carbon steerer

Measure twice and cut once. You can't make a steerer longer.

1. **Set your height first.** Ride the bike with all the spacers stacked above the stem until you know your bar height. The cockpit section of this [series](/bike-building/) covers working that out.
2. **Mark the cut.** Most forks want the top of the steerer 2 to 5mm below the top of the stem, so the top cap compresses the stack and doesn't bottom out on the steerer. Check your fork maker's number, along with their maximum spacer height.
3. **Use a saw guide and a carbon blade.** A guide like the [Park Tool SG-6](https://competitivecyclist.g39l.net/c/7560185/368279/5416?partnerpropertyid=9255796&u=https%3A%2F%2Fwww.competitivecyclist.com%2Fpark-tool-threadless-fork-saw-guide-sg-6) keeps the cut square. Use a fine-tooth or carbide grit blade and wrap the cut line in tape so the fibers don't splinter.
4. **Use the right plug.** Carbon steerers need an expanding compression plug, not a star nut, and a torque wrench on every bolt.

## Headsets on my own builds

Four bikes I've built recently show how much "integrated" can vary once a brand starts hiding cables in the front end.

**[Specialized Tarmac SL9](/posts/tarmac-sl9-actual-frame-weight/).** No cups at all. The bearings sit straight in the frame, and Specialized uses the same custom bearing at both ends: 49.5mm outside, 40.5mm inside, 6.5mm thick, with 45x45° angles. It's the same bearing the SL8 and Aethos 2 use, so one part covers the top and bottom. You won't find that size in a generic headset catalog, so replacements come from [Specialized (part S162500005)](https://www.specialized.com/om/en/road-headset-bearing-495mm/p/4239805) or an aftermarket kit made for the SL8, like Cane Creek's Hellbender Lite.

**[Cannondale SuperSix Evo Gen 5](/posts/cannondale-supersix-evo-2026-xplr-1x-build/).** Also integrated, with the crown race built into the fork, but the steerer isn't round. Cannondale's Delta steerer has a triangular profile, going from 1-1/8" at the top to 1-1/4" at the crown, and the flat side gives the cables room to pass without oversized bearings. The catch is the spacers. Delta uses Cannondale's own, and they don't line up with every third-party cockpit. On my build I had to 3D print an adapter to get the Delta spacers to work with a Vision Metron 5D EVO bar and stem.

**[Stumpjumper 15 Alloy](/posts/stumpjumper-15-alloy-build/).** The mountain bike is the odd one out. The bearings sit in pressed-in cups, and the frame came with both a 0° cup and a ±1° cup. Swapping cups changes the head angle, which is part of how the frame gets its six-way geometry adjustment. When the bearings wear out, replace just the bearings and keep the cups, since the cups are what set the angle.

**[Factor Ostro VAM V2](/posts/factor-ostro-vam-v2-build/).** Integrated, but in sizes you can actually look up: IS41/28.6 on top and IS49/37 on the bottom, so a 1-1/8" upper bearing and a 1-3/8" lower. Factor kept the top bearing small even with internal routing, which keeps the head tube narrow, and it has been fitting [CeramicSpeed SLT bearings](https://ceramicspeed.com/products/ceramicspeed-ohd-kit-for-factor-o2-ostro) to the Ostro. These bearings use 36/45° angles, not Specialized's 45/45°, so bearings from the two brands don't swap even when the diameters look close. On my build I designed an ASA 3D printed spacer to match the Tavelo Avro integrated bar and stem.

The pattern across all four: once cables run through the headset, the bearing is only half the story. The spacers, top cover and steerer shape are what lock you into a brand's parts, so check those before you buy anything aftermarket.

## Which headset to buy

If your frame came with its headset, keep it, and buy replacement bearings in the same size and angle when it wears out. For standard frames:

- **[Cane Creek 40-Series](https://competitivecyclist.g39l.net/c/7560185/368279/5416?partnerpropertyid=9255796&u=https%3A%2F%2Fwww.competitivecyclist.com%2Fcane-creek-40-series-headset)**: affordable, sold as separate tops and bottoms for almost every SHIS code, and easy to find bearings for.
- **[Cane Creek 110-Series](https://competitivecyclist.g39l.net/c/7560185/368279/5416?partnerpropertyid=9255796&u=https%3A%2F%2Fwww.competitivecyclist.com%2Fcane-creek-110-series-headset)**: better seals and a long warranty.
- **[Chris King InSet 2](https://competitivecyclist.g39l.net/c/7560185/368279/5416?partnerpropertyid=9255796&u=https%3A%2F%2Fwww.competitivecyclist.com%2Fchris-king-inset-2-headset-ckg0033)**: the long-life option for ZS frames, if you're keeping the bike for years.

If the frame uses integrated routing, start with the frame maker's own parts. Only go aftermarket once you've confirmed the exact top cover and spacer system.

For the rest of the build, the [bottom bracket guide](/posts/bottom-bracket-standards-guide/) and the [freehub and axle guide](/posts/freehub-and-axle-standards-guide/) cover the other two places a frame decides what parts you can use.

*Mizubikes may earn a commission from links in this post.*
