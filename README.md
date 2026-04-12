# Gcam-lmc-xml-file
Detail Booster 📈 Color Booster 🎨 De-Noise AI Algorithm 🤖 Low Light Extreme Mode 🌑 HDR Enhancer 🌊 Contrast Optimizer 🔍 Sharpness Refiner 💡

🔧 What is GCam LMC?
Google Camera LMC (by BSG / Urnyx05) is a ported version of Google's Pixel camera app, modded to run on non-Pixel Android devices. LMC 8.4 is one of the most stable and feature-rich builds available for MediaTek Dimensity chipsets. Unlike the stock camera, GCam uses Google's computational photography pipeline — including HDR+, Night Sight, and Astrophotography — to dramatically improve photo quality even on mid-range hardware.

📄 About This XML Config
This XML file is a hand-tuned settings configuration for GCam LMC 8.4 designed specifically for MediaTek Dimensity devices. It unlocks and optimizes four core enhancements:

1. 🔍 Detail Booster
Sharpens fine textures like fabric, skin pores, leaves, and architectural lines without introducing artificial halos or edge artifacts. Works by tweaking the sharpening pipeline inside GCam's post-processing stack — pushing more detail recovery from RAW data before compression.

What it does:

Increases local contrast around edges
Recovers fine texture lost in standard JPEG compression
Prevents over-smoothing in HDR+ processing
2. 🎨 Color Booster
Enhances color saturation, white balance accuracy, and tone mapping so photos look vivid and natural — not washed out like many MediaTek stock cameras. This config pushes the color science closer to what Pixel devices produce natively.

What it does:

Boosts saturation in greens, blues, and skin tones selectively
Corrects the slight warm/yellow tint common in Dimensity ISPs
Improves shadow color rendering so dark areas retain color instead of going gray
3. 🤖 De-Noise AI Algorithm
Uses GCam's built-in multi-frame noise reduction (MFNR) combined with tuned parameters to reduce noise in low-light and high-ISO shots without destroying detail. Unlike aggressive NR that paints over texture with plastic-looking smoothness, this config balances noise suppression with detail retention.

What it does:

Captures multiple frames and aligns them before merging (temporal NR)
Reduces chroma noise (color speckles) more aggressively than luminance noise
Preserves edge sharpness while smoothing flat surfaces like walls and skies
Works best with Night Sight enabled; also improves daytime shadows

4. 🌑 Low Light Extreme Mode
Activates an aggressive Night Sight profile tuned for very dark environments — indoor low-light, nighttime outdoor scenes, and candle-lit settings. This mode extends exposure time, increases frame count for merging, and dials up the RAW processing to pull detail out of near-darkness.

What it does:

Forces longer exposure windows for maximum light capture
Increases the number of frames merged for better SNR (Signal-to-Noise Ratio)
Reduces motion compensation sensitivity slightly for static subjects (tripod/resting shots)
Enhances shadow lift while controlling highlight blowout
Best used for static scenes — moving subjects will ghost/blur

-----------------------------------------------------------------------
GCAM LMC COMPATIBILITY BY SERIES
-----------------------------------------------------------------------
Series                  GCam LMC Support   Notes
----------------------  -----------------  -------------------------------------------
Dimensity 9000-9300     Full               HAL3 supported, best results
Dimensity 8000-8300     Full               HAL3 supported
Dimensity 7000-7300     Full               Use MTK XML configs
Dimensity 6000-6300     Partial            Limited AWB tuning
Helio G99 / G96         Full               Best 4G Helio for GCam
Helio G88 / G85         Partial            Night Sight works, limited RAW
Helio P / A series      Limited            HAL3 may not be exposed by OEM

=======================================================================


