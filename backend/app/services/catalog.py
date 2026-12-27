CATALOG = [
 {"id":"getting-started","title":"How practice works","category":"Getting started","status":"available",
  "description":"Choose a reviewed lesson, observe its demonstration, then practise only if camera recognition is enabled for that sign.",
  "review_status":"Product guidance; not an ISL sign definition."},
 {"id":"isl-library","title":"ISL sign library","category":"Learning","status":"awaiting-review",
  "description":"Sign-specific demonstrations and explanations will appear after review by an ISL-competent educator.",
  "review_status":"No sign-specific content has been verified yet."}
]

def answer_question(question):
    q = question.casefold()
    if any(x in q for x in ["translate","sentence","conversation","fluent"]):
        answer = ("This release does not translate continuous ISL or full sentences. ISL uses grammar, facial expression, "
                  "body movement and spatial context as well as handshapes. Use a qualified ISL teacher or interpreter for complete communication.")
    elif any(x in q for x in ["camera","privacy","video","record"]):
        answer = ("Camera access is used for the practice preview and landmark processing. This release does not save camera frames "
                  "or upload recordings by default. Stop the camera when finished.")
    elif any(x in q for x in ["wrong","error","confidence","accuracy"]):
        answer = ("A recognition result is a model estimate for supported classes, not proof that a sign is correct. "
                  "If it is uncertain, follow the reviewed lesson or ask an ISL educator.")
    else:
        answer = ("I can explain the practice workflow, camera privacy and recognition limitations. "
                  "Sign-specific instructions will appear only after review by an ISL-competent educator.")
    return {"answer":answer,"grounding":"SIGNBRIDGE product guidance","sign_definition_provided":False}
