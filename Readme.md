# External Action Loader (Blender Add-on)

A lightweight Blender add-on (Blender 4.0+) that lets you append and assign **Action assets** from external Asset Libraries directly onto your active Armature in a single click.

## Why this add-on?

By default, Blender's Asset Browser prevents dragging and dropping multi-frame `Action` assets from external `.blend` libraries directly onto an Armature in the 3D Viewport. 

**External Action Loader** solves this by:
- Appending the selected Action asset from your external library in one click.
- Immediately assigning it to your active Armature.
- Clearing the `Asset` flag from the imported Action in your working file so your `Current File` library stays clean and uncluttered.

---

## Installation

1. Download `external_action_loader.py` from this repository.
2. Open Blender and go to **Edit › Preferences › Add-ons**.
3. Click the drop-down arrow (`▾`) in the top-right corner and select **Install from Disk…** *(or click **Install…** on older Blender 4.x versions)*.
4. Select `external_action_loader.py` and check the box next to **Animation: External Action Loader** to enable it.

> For more details on installing third-party add-ons, see the official [Blender Add-ons Documentation](https://blender.org).

---

## How to Use

1. Select your **Armature** in the 3D Viewport or Outliner (make sure it is the active object).
2. Open the **Asset Browser** and select any **Action** asset from your library.
3. Apply the animation using either method:
   - **Right-Click Menu:** Right-click on the Action thumbnail and select **Apply Action to Armature**.
   - **Side Panel (`N`):** Click the **Apply Action** button at the very top of the side panel (above *Preview*).

The animation is instantly loaded and assigned to your Armature.

---

## Note

Project generated with the assistance of Google Gemini.

---

## License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)** — see the [LICENSE](LICENSE) file for details.
