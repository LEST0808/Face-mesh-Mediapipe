import cv2
import mediapipe as mp

INPUT_FILE = "Vichaiwat.jpg"  # <<<<< Input vid or pic here
### Vichaiwat.jpg
### ohm2.0.mp4

SCALE_PERCENT = 70

mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
mp_face_mesh = mp.solutions.face_mesh

cap = cv2.VideoCapture(INPUT_FILE)
if not cap.isOpened():
    raise SystemExit(f"Could not open '{INPUT_FILE}'. Put it in the same folder as this script.")

frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
is_image = frame_count == 1

print("##############################")
print("Detected input: IMAGE" if is_image else "Detected input: VIDEO")
print("##############################")

if not is_image:
    # Output size must match the RESIZED frames, otherwise the .avi will be empty
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) * SCALE_PERCENT / 100)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) * SCALE_PERCENT / 100)
    fps = cap.get(cv2.CAP_PROP_FPS)
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter('annotated_video.avi', fourcc, fps, (width, height))

with mp_face_mesh.FaceMesh(
    static_image_mode=is_image,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as face_mesh:

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break

        width = int(frame.shape[1] * SCALE_PERCENT / 100)
        height = int(frame.shape[0] * SCALE_PERCENT / 100)
        resized_frame = cv2.resize(frame, (width, height))

        frame_rgb = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(frame_rgb)

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                mp_drawing.draw_landmarks(
                    image=resized_frame,
                    landmark_list=face_landmarks,
                    connections=mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_tesselation_style()
                )
                mp_drawing.draw_landmarks(
                    image=resized_frame,
                    landmark_list=face_landmarks,
                    connections=mp_face_mesh.FACEMESH_CONTOURS,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_contours_style()
                )
                mp_drawing.draw_landmarks(
                    image=resized_frame,
                    landmark_list=face_landmarks,
                    connections=mp_face_mesh.FACEMESH_IRISES,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_iris_connections_style()
                )

        cv2.imshow('Face Mesh', resized_frame)

        if is_image:
            cv2.imwrite('annotated_image.png', resized_frame)
            cv2.waitKey(0)
            break
        else:
            out.write(resized_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

cap.release()
if not is_image:
    out.release()
cv2.destroyAllWindows()
