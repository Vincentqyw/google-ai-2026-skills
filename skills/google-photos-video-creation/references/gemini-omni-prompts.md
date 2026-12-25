# Gemini Omni Official Verbatim Video Prompt Library (Tip 56)

Source: DeepMind Gemini Omni showcase (`https://deepmind.google/models/gemini-omni/`). Supports text + image + audio + up to **3s reference video**; draft at **360p**, standard **720p**, upscale to **1080p / 4K** (`16:9` or `9:16`); embeds **SynthID** + **C2PA**.

## 1. Transform Real Scenes (Trigger-Action Style Shifts)
- `When the person touches the mirror, make the mirror ripple beautifully like liquid, and the person's arm turns into reflective mirror material`
- `When the person touches the mirror, the person transforms into a detailed monochrome line art drawing`
- `When the person touches the mirror, the person suddenly transforms into a cute felted stuffed puppet version with large googley eyes and glasses`
- `When the person touches the mirror, the person instantly transform into a vintage monochrome transparent 3d line art hologram, inside of a monochrome 3d holodeck maintaining the structure and details of the room and environment`
- `When the person touches the mirror, the entire environment turns into 3d voxel art`

## 2. Reimagine Action & Synchronized Audio
- `Make it look like the weird shape of my hand hole super zooms and magnifies the ground it's looking at in sharper quality.`
- `When the finger in <video> touches the animal toy play the sound the animal makes`
- `The lights of the apartments start turning on in sync with the music.`

## 3. Edit Real Videos with Image References (Keep Original Until Trigger)
- `When the hand opens, make a vast 3d architectural structure based on this image start building upward, sitting in the palm of the hand, reflecting prismatic light onto the hand and table. It builds with a 3d wireframe holographic effect. No music, just realistic real world sound.`
- `When the hand opens, reveal a sun floating in the center of the hand (sun should be animated, subtle solar flare movement) with bronze balls orbiting around it in mid air (no wires). When the hand opens make the lights dim to become nighttime, but keep the video the same until the hand opens. No music, just realistic sound.`
- `When the hand opens, reveal a physical photorealistic flying machine based on this sketch, floating above the hand, propeller spinning. No music, just realistic sound.`

## 4. Multi-Turn Conversational Video Editing & Swaps
- **3-Turn Chain**:
  1. `Transport the violinist to the image environment`
  2. `Make the violin invisible`
  3. `Change the camera angle to be over the violinist’s shoulder.`
- **Object / Character Swap**:
  - `Change spaceship to <object>`
  - `turn me into this character`

## 5. Real-World Physics & Educational Explainers
- `A marble rolling fast on a chain reaction style track, continuous smooth shot`
- `claymation explainer of protein folding, everything is made out of clay, no hands, stop motion, accurate`
- `A skeuomorphism stop motion explainer about how the brain hippocampus works with a compelling voiceover. Don’t add seahorses. No voice cuts at the end. Don’t add text.`

## 6. Onscreen Text Synced to Rhythm & Action
- `The video shows items of the alphabet. An unusual item starting with each letter is shown sitting on a table (like a Capybara for C, disco globe for D and Lava Lamp for L). All 26 letters must be represented by 26 items with matching lower thirds displaying the letter. Only one item and lower third at a time. Each lower third must look like a black marker written on a slip of paper in the bottom left. Rapid fire, roughly 9 frames per item at 24FPS. Last frame is a slip of paper "THE END". The whole video is accompanied by calm smooth music.`
- `word by word, one word on a the screen at a time: did, you, know, that, this, model, can, do, pretty, good, text!? each word appears with a different animated style, perfect pacing to a rhythm, sizzle reel`

## 7. Multi-Input, Motion/Pose/Style Transfer & Sketch Guidance
- `Referring to the extreme camera movement, perspective, and distortion in <video>, create a front-facing full-body walk cycle of the character from <image>, quickly style-shifting into multiple visual styles during the walk cycle, starting from realistic cinema. Keep the environment, only change styles. Hard cut backgrounds always centering the sky. Continuous walking, continuous audio, and style shifts in perfect sync to the beat of the audio. Cinematic, 16:9.`
- `Add harp sounds synchronized to when I touch each fern leaf. Change the leaf structure to all resemble semi translucent 3d bioluminescent plant life, with bioluminescent fireflies flying around it that react as I play, in sync with the sounds, subtle bokeh depth of field dynamic lighting, relecting off the walls in the room, keeping the room structure the same`
- `Imagine the world gradually changing into retro futuristic style (grainy and moody as <image>) as I walk. Use the audio for a retro-futuristic background music. 10s.`
- `Apply the pose and motion from input video to provided character from this image. Apply style from image reference to the new video`
- `Rose is made from this crystal-like material`
- `Apply the motion of the whale swimming from the provided video to the provided image of fluid reflective material. Do not show the whale or water; instead, have this reflective moving material form a shape that resembles the whale as it swims. Replace water with white smooth material shapes that move`
- **Sketch-to-Video Motion Guide**: `turn this into realistic footage, using the drawing only as a guide for movement, do not show the drawing in the final video`

## 8. First/Last Frame Seamless Single-Shot Transitions & Scientific Micro-Photography
- `The camera zooms into the TV screen, where we see the same woman and the same scene from the beginning. Seamless video. One continuous shot, no jump cuts.`
- `A close-up low-angle shot of a stylish drummer in a beige suit playing a red drum kit in a grand hall transitions as the camera whip-pans to the side, revealing an older saxophonist playing alongside a ballet dancer spinning in a white outfit under soft purple stage lights. One continuous shot, no jump cuts.`
- `A microscopic view of iridescent marine diatoms, displaying intricate, glass-like silica shells with breathtaking natural symmetry. The colors range from deep volcanic amber and warm copper to vibrant turquoise and violet, mimicking the rich palette of earth and ocean. Tiny, delicate structures glow softly against a clean dark field background. High-fidelity scientific imaging, sharp details, organic textures, micro-photography. Maintain the microscope lens effect throughout the entire video.`

## Prompting Craft Takeaways
1. Explicitly state **what must stay unchanged** (`keeping the room structure the same`, `keep the video the same until the hand opens`, `do not show the drawing in the final video`).
2. Explicitly direct **audio** (`No music, just realistic real world sound`, `No voice cuts at the end`, `in perfect sync to the beat of the audio`).
3. Explicitly specify **shot continuity and constraints** (`One continuous shot, no jump cuts`, `roughly 9 frames per item at 24FPS`, `Cinematic, 16:9`, `Don’t add text`).
