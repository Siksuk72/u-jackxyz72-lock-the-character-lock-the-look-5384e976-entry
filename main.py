"""Lock the Character, Lock the Look — a reusable AI-video formula.

Craft choices: the entry is a dense, numbered production recipe rather than
prose advice — every line is an instruction a creator can check off. It opens with concrete identity anchors for an original
character (face, hair, outfit, proportions, palette) because recognisability
comes from repeating exact anchors, not from hoping a model remembers. The
shot template forces those anchors verbatim into every prompt alongside one
action, camera, place, light, style, and a negative prompt. Continuity is
handled mechanically: fixed model/seed family, reference weight, first-frame
image-to-video, locked wardrobe/props/set, and end-frame-to-start-frame
chaining across cuts. Sound is locked the same way — one voice profile and
preset, dialogue timed to a speakable rate, lip-sync generated against the
final audio. The QC and troubleshooting steps close the loop with checkable
fixes (deflicker, interpolation, upscale, export settings, and a symptom-to-
fix table) so the formula is runnable end to end by anyone.
"""

from pathlib import Path

ENTRY = """LOCK THE LOOK
1 IDENTITY|orig. Mira,9,round face,copper bob+teal bow,freckles,mustard overalls,red sneakers,3-head build,#F2B705/#0E7C7B|sheet:front/side/back,6 expressions,4 poses|3-5 refs;anchors fixed
2 SHOT|[anchors verbatim]+[one action]+[close/med/wide,lens,angle,move]+[place,time,light]+[soft 3D,warm rim]+neg:morph,extra fingers,outfit,text|3-5s/shot
3 CONTINUITY|same model/seed,ref/LoRA/adapter .7-.9,i2v from approved 1st frame|lock wardrobe/props/set|N end frame=N+1 start|match eyeline/screen/light direction
4 SOUND|one voice:age/pitch/accent/pace,same TTS/clone preset+seed|dialogue ≤2.5 words/s,mark pauses|lip-sync to audio|room tone,music -18dB under voice,SFX on cuts
5 QC|check face/hair/outfit/cut|deflicker,interpolate 24fps,upscale 1080x1920,denoise,color-match|H.264 CRF18,AAC192k,captions burned+sidecar
6 FIX|drift→raise ref,shorten|outfit swap→repeat anchors+neg|lips off→re-time,fewer words|jumpy→match frames,6f dissolve|voice shift→reuse preset"""


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
