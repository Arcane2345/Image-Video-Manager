import streamlit as st
from PIL import Image
import cv2

st.write("# Welcome to the File Manager")
file = st.file_uploader("Upload an image file", type=["png", "jpg", "jpeg", "mp4"])
if file is not None:
    with st.expander("File Details"):
        if file.type == "video/mp4":
            st.video(file)
            st.write(f"File name: {file.name}")
            st.write(f"File size: {file.size} bytes")
        else:
            st.image(file)
            st.write(f"File name: {file.name}")
            st.write(f"File size: {file.size} bytes")
    if file.type != "video/mp4":
        st.write("## File Operations")
        operation = st.selectbox("Select an operation", ["Choose", "Grayscale Conversion", "Resize Image", "Rotate Image"])
        if operation == "Grayscale Conversion":
            if st.button("Perform Operation"):
                image = Image.open(file)
                grayimg = image.convert("L")
                st.success("Grayscale conversion successful!")
                st.image(grayimg)
        if operation == "Resize Image":
            image = Image.open(file)
            new_width = st.number_input("Enter new width", step=1)
            new_height = st.number_input("Enter new height", step=1)
            if st.button("Perform Operation"):
                if new_width <= 100 or new_height <= 100:
                    st.error("Width and height must exceed 100 pixels.")
                elif new_width > 5000 or new_height > 5000:
                    st.error("Width and height must not exceed 5000 pixels.")
                else:
                    resized_image = image.resize((int(new_width), int(new_height)))
                    st.success("Image resized successfully!")
                    st.image(resized_image)
        if operation == "Rotate Image":
            image = Image.open(file)
            angle = st.number_input("Enter rotation angle (in degrees)")
            if st.button("Perform Operation"):
                if angle < 0 or angle > 360:
                    st.error("Angle must be between 0 and 360 degrees.")
                else:
                    rotated_image = image.rotate(angle)
                    st.success("Image rotated successfully!")
                    st.image(rotated_image)
    st.divider()
    if file.type == "video/mp4":
        st.write("## File Operations")
        operation = st.selectbox("Select an operation", ["Choose", "Grayscale Conversion", "Slow Video", "Fast Video", "Flip Video"])
        if operation == "Grayscale Conversion":
            if st.button("Perform Operation"):
                with open("input.mp4", "wb") as f:
                    f.write(file.getbuffer())
                cap = cv2.VideoCapture("input.mp4")
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                fps = cap.get(cv2.CAP_PROP_FPS)
                fourcc = cv2.VideoWriter_fourcc(*"mp4v")
                out = cv2.VideoWriter("grayscale.mp4", fourcc, fps, (width, height), False)
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                    out.write(gray)
                cap.release()
                out.release()
                st.success("Grayscale conversion successful!")
                st.video("grayscale.mp4")
        elif operation == "Slow Video":
                slow = st.number_input("Enter the speed to slow the video by")
                if slow > 0:
                    if st.button("Perform Operation"):
                        with open("input.mp4", "wb") as f:
                            f.write(file.getbuffer())
                        cap = cv2.VideoCapture("input.mp4")
                        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                        fps = cap.get(cv2.CAP_PROP_FPS)
                        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
                        slow_fps = fps / slow
                        out = cv2.VideoWriter(
                            "slow.mp4",
                            fourcc,
                            slow_fps,
                            (width, height)
                        )
                        while True:
                            ret, frame = cap.read()
                            if not ret:
                                break
                            out.write(frame)
                        cap.release()
                        out.release()
                        st.success("Video slowed successfully!")
                        st.video("slow.mp4")
                else:
                    st.error("Slow Speed must be greater than 0")
        elif operation == "Fast Video":
            fast = st.number_input("Enter the speed to increase the video by")
            if fast > 0:
                if st.button("Perform Operation"):
                    with open("input.mp4", "wb") as f:
                        f.write(file.getbuffer())
                    cap = cv2.VideoCapture("input.mp4")
                    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                    fps = cap.get(cv2.CAP_PROP_FPS)
                    fast_fps = fps * fast
                    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
                    out = cv2.VideoWriter(
                        "fast.mp4",
                        fourcc,
                        fast_fps,
                        (width, height)
                    )
                    while True:
                        ret, frame = cap.read()
                        if not ret:
                            break
                        out.write(frame)
                        cap.release()
                        out.release()
                        st.success("Video sped up successfully!")
                        st.video("fast.mp4")
        elif operation == "Flip Video":
            flip_direction = st.selectbox(
                "Select flip direction", ["Horizontal", "Vertical"])
            if st.button("Perform Operation"):
                with open("input.mp4", "wb") as f:
                    f.write(file.getbuffer())
                cap = cv2.VideoCapture("input.mp4")
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                fps = cap.get(cv2.CAP_PROP_FPS)
                fourcc = cv2.VideoWriter_fourcc(*"mp4v")
                out = cv2.VideoWriter(
                    "flipped.mp4",
                    fourcc,
                    fps,
                    (width, height)
                )
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                    if flip_direction == "Horizontal":
                        flipped = cv2.flip(frame, 1)
                    else:
                        flipped = cv2.flip(frame, 0)
                    out.write(flipped)
                    cap.release()
                    out.release()
                    st.success("Video flipped successfully!")
                    st.video("flipped.mp4")