# agk2desking

[中文](README.md) | [English](README.en.md)

agk2desking is an Agent Skill and Python CLI for office furniture sales, design, and marketing teams. Start with a client brief, a site photo, or a product shot. Use AIGOKEY to plan a scene, generate or edit an image, and turn an approved image into a video. Files are saved locally. The current version is `0.4.0`.

New users can [install the tools](#installation) and [preview a request offline](#offline-preview). If the skill is already configured, try [comparing meeting room colors](#compare-meeting-room-colors).

## Start with the materials you have

| Starting material | What to do | What to check |
| --- | --- | --- |
| Client brief or site notes | Separate confirmed requirements from open questions, then draft a proposal or storyboard | Peak occupancy, measurements, sources |
| Empty office photo and product shots | Place a workstation cluster in a specific area, keeping columns, carpet, and aisles in place | Seat count, desk legs, divider joints, clearance |
| Approved layout and a finish sample | Change only the worktop or upholstery and save a second option | Unintended changes to other parts or the camera angle |
| Product photos and specifications | Prepare catalog images, lifestyle shots, and product copy for several SKUs | Model numbers, connectors, casters, evidence for claims |
| Approved scene | Use it as the first frame of a vertical product clip or a landscape trade show video | Cropping and changes in product geometry as the camera moves |

## Installation

Requires **Python 3.10+**. The repository includes the `agk2llm`, `agk2img`, and `agk2video` clients. The examples use Windows PowerShell.

```powershell
git clone https://github.com/wonder-o/agk2desking.git
Set-Location agk2desking
```

- **For Codex**, copy the entire `agk2desking` folder into `~/.codex/skills/`. If you set `CODEX_HOME`, use its `skills/` directory. Check that `skills/agk2desking/SKILL.md` exists, open a new session, and type `$` to find `agk2desking`.
- **For CLI use**, run the commands below from the repository root. On macOS and Linux, use `python3` if needed.
- **For local resizing and markup validation**, install Pillow with `python -m pip install Pillow`.

## Offline preview

Preview all three requests without an API key. The output shows the models, image destination, and video settings.

```powershell
python -X utf8 scripts/agk2desking.py run --prompt "A small meeting room with a round light oak table and four blue-gray chairs. Slowly push in toward the tabletop." --out-dir output/meeting-v1 --video-model muse-video --duration 8 --ratio 16:9 --dry-run
```

Look for `"dry_run": true`, `"seconds": "8"`, and `"aspect_ratio": "16:9"`. The values `{image_prompt}`, `{video_prompt}`, and the first-frame URL are placeholders. The preview runs locally without uploading files, creating media, or estimating charges.

## Configure AIGOKEY

Create an API key on the [AIGOKEY website](https://www.aigokey.com). All three clients share one key and use the fixed gateway `https://llm.aigokey.com`.

```powershell
python -X utf8 scripts/agk2desking.py configure --prompt-key
python -X utf8 scripts/agk2desking.py doctor
```

Enter the key at the hidden terminal prompt. Settings default to `~/.agk2desking/config.json`. You can also set `AGK2DESKING_API_KEY`. A saved key takes precedence. The `doctor` command checks local configuration only. Check your balance and model access on the platform. Keep keys out of chats and source control.

> **Cost and privacy** · Live requests send prompts and relevant assets to AIGOKEY. Planning, images, and videos may incur separate charges. Confirm permission to upload files and redact client names, contract prices, access codes, and screen contents.

## Using the skill in Codex

Invoke the skill with `$agk2desking`. Attach images in order and explain what each one controls, what to preserve, and where to stop. Send each prompt separately.

### Compare meeting room colors

Start without reference images. Check the table legs and chair count before sending the second prompt.

> $agk2desking Make one 1536x1024 landscape concept image for a meeting room color review. Center a round light oak table with four evenly spaced blue-gray chairs, each with four legs. Window light from the right, white walls, no people or text. Save meeting_A.png and return the path. No video.

> $agk2desking Edit meeting_A.png. Change only the four seat cushions to olive green. Preserve the chair backs, legs, tabletop, lighting, and camera angle. Save meeting_B.png separately and wait for my selection.

### Place workstations in a site photo

Attach the site photo, desk cluster, and chair photo in that order. In the second round, attach a walnut sample and change just the worktop finish.

> $agk2desking Use photo 1 as the site. Place one six-person bench by the window, with two facing rows of three. Keep the black angled legs and light wood tops from photo 2. Use photo 3 only for the gray chairs. Preserve the columns, carpet, aisle, and camera angle from photo 1. Save one A.png and wait for approval.

> $agk2desking Start from A.png. Use the attached walnut sample only for the worktops. Keep the black legs, gray chairs, dividers, and camera position. Save B.png and compare the warmth and brightness of the two options in two sentences. Leave out pricing.

### Turn an approved image into a product clip

Attach an approved 9:16 scene. The agent can go straight to the video client and skip planning and image generation.

> $agk2desking Use C07_approved.png as the first frame of one 6-second vertical muse-video clip, 9:16. Push in slowly on the mesh backrest. Keep the chair still and hold the final shot for one second. Skip image generation. Save C07_06s.mp4 and return the task ID and file path.

## CLI and models

| Stage | Built-in model | Standalone commands | Model flag for `run` |
| --- | --- | --- | --- |
| Brief analysis and prompt planning | `gpt-6.3-astra` | `agk2llm.py plan` | `--llm-model` |
| Image generation, editing, and batches | `gpt-image-flash` | `agk2img.py generate / edit / batch` | `--image-model` |
| Video creation, status, and download | `muse-video` | `agk2video.py create / get / wait` | `--video-model` |

Command-line model flags take precedence over saved settings, followed by built-in defaults. Run `python -X utf8 scripts/agk2desking.py run --help` for available models and flags.

### One image followed by one video

When ready to submit, remove `--dry-run` from the [offline preview](#offline-preview). A live `run` plans both prompts, generates or edits one image, uploads it, creates the video, and downloads it. **Use separate commands if you want to approve an image first.** Writing “wait for approval” in `--prompt` will not pause `run`.

- Read a UTF-8 brief with `--prompt-file brief.txt`. Repeat `--image` to supply images in order for both planning and editing. Use the video client directly for an already approved image.
- Set final prompts with `--image-prompt` and `--video-prompt`. The planning call still runs. Set dimensions, aspect ratio, and duration with explicit flags.
- Use `--size` for image pixels. A `1536x1024` image is 3:2, so allow for cropping in a 16:9 video. The generated image is the first frame by default. Use `--video-role reference_image` for visual guidance or `--video-role last_frame` for the closing frame.
- `muse-video` accepts 1–10 seconds and defaults to 10. Omit `--resolution`. For requests of 11–60 seconds, the client rounds up to a fixed 20, 30, 40, 50, or 60-second model. **A 12-second request selects the 20-second model.** Check the preview before submitting.

### Generate and edit separately

Each command submits one image job. Review option A before running the second command. Neither command starts a video job.

```powershell
python -X utf8 scripts/agk2img.py generate --prompt "Round light oak table, four blue-gray chairs with four legs each, window light from the right, white walls" --size 1536x1024 --out output/meeting_A.png
python -X utf8 scripts/agk2img.py edit --image output/meeting_A.png --prompt "Change only the four seat cushions to olive green. Keep all other details and the camera angle." --size 1536x1024 --out output/meeting_B.png
```

For catalog batches, pass a JSONL file with one job per line to `agk2img.py batch`. For a trade show video, use `agk2llm.py plan` to draft a storyboard and produce each shot separately. See the [command guide](references/run.md) for image upload, video creation, and download examples.

## Outputs and recovery

A full `run` saves files under `--out-dir`. Choose a fresh directory for each revision. The pipeline stops if any of its target files already exist.

| File | Contents |
| --- | --- |
| `plan.json` | Original brief, models, and final image and video prompts |
| `image.png`, `image.manifest.json` | Finished image and image job record |
| `video-task.json` | Video task ID and model, when the service returns an ID |
| `video.mp4` | Downloaded video |

A remote task can continue after a local timeout. Use the original key and replace the relevant placeholder with the existing task ID.

```powershell
python -X utf8 scripts/agk2img.py wait --task-id IMAGE_TASK_ID
python -X utf8 scripts/agk2video.py wait VIDEO_TASK_ID --download recovered.mp4
```

Add `--out recovered.png` if the local image output record is missing. If you have no ID, check local records and the platform’s task history before resubmitting to avoid duplicate charges. If only the video is missing, keep the approved image for reuse.

## Delivery checks and project resources

Check furniture counts, left and right orientation, hardware, and changes in geometry during camera movement. Label concept images clearly. Verify dimensions and aisle clearances against site measurements and drawings, and match colors against physical samples. Share only selected deliverables. Keep configuration files and task records private.

[Skill instructions](SKILL.md) · [Command guide](references/run.md) · [Image API](references/api-contract.md) · [Video API](references/api-reference.md) · [agk2img project](https://github.com/wonder-o/agk2img-skill) · [agk2img component license](LICENSE-agk2img.txt)
