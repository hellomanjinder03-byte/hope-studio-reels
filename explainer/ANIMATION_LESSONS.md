# Animation lessons (owner sent 27 Dec 2026: "3D Scene Prompt Pack", @ace.with.adarsh, Marine Drive reel)

How a photo becomes a premium 3D scene in Three.js. 9 passes, in this order, each ending with the same check.

THE CHECK AFTER EVERY PASS (most important lesson):
Take a screenshot, compare it with the real reference photo, list the 3 biggest differences, fix them.
For a mood change (night, rain): list the 3 things that look least like a real photo of that place in that mood.
Feedback must be specific ("the cars are floating"), never "make it better".

0. Block out: real sizes in metres, the photo's exact camera angle, plain boxes only (road, footpath, sea, buildings).
1. Procedural modelling: boxes become buildings with floors, framed windows, balconies, columns, rooftop tanks;
   add sea wall, lane lines, street lights. Vary every building's height and colour.
2. PBR materials: rough asphalt, tiled footpath, plaster walls, reflective glass. A real sky lights the scene (HDR/PMREM).
   Keep bumps subtle.
3. Instancing: full traffic in the correct lanes for the country, buses, people walking and sitting, palms, small life
   details (boats, a stall, sellers). Vary colour, size, spacing. Everything moves. 60 fps: simplify far away things.
4. Shadow mapping: low sun, long shadows, every car, person and tree has a shadow touching the ground (no floating).
5. Water shader: moving waves, real reflections of sky and buildings, foam near rocks.
6. Emissive lighting for night: warm amber street lights that actually light the road and people, lit windows, shop
   signs, headlights, red tail lights, reflections in the water. Evening sky: deep blue on top, last orange at the horizon.
7. Particles: rain, splashes, mist, wave spray; palms sway; occasional lightning; wet road reflecting the lights; umbrellas.
8. Bloom + grade: soft bloom only on bright lights (never blown out), contact shadows where things touch the ground,
   slight motion blur, colour grade: blue shadows, warm highlights, slightly darker edges (vignette).

## Where our engines stand (dxb3d/world2.js)
Already used: shadow maps, InstancedMesh, MeshStandard/MeshPhysical, PMREM sky light, emissive, Points particles.
MISSING, add next: (a) bloom pass on lights only, (b) proper water shader with reflections (Gulf, Creek, Palm),
(c) final colour grade + vignette + contact shadows, (d) the screenshot vs real photo 3 differences loop on EVERY
reel scene, using a real photo of the place (owner rule: show the real subject).

## Apply to every page
* Dubai explainer, World Decoded, money.animated: build the scene from a real photo of the real place, pass by pass.
* XAU story reels: same check: compare stills with the reference reel, list 3 differences, fix, before rendering.
