import grpc
import numpy as np

import multimodal_unary_pb2
import multimodal_unary_pb2_grpc


channel = grpc.insecure_channel("localhost:50051")

stub = multimodal_unary_pb2_grpc.GemmaUnaryServiceStub(
    channel
)


# ------------------------------------------------
# Text -> Text
# ------------------------------------------------
response = stub.TextToText(
    multimodal_unary_pb2.TextRequest(
        text="Hello MCP"
    )
)

print("TextToText:")
print(response.text)


# ------------------------------------------------
# Text -> Image
# ------------------------------------------------
response = stub.TextToImage(
    multimodal_unary_pb2.TextRequest(
        text="Generate image"
    )
)

print("\nTextToImage:")
print(response.image_bytes)


# ------------------------------------------------
# Image -> Text
# ------------------------------------------------
response = stub.ImageToText(
    multimodal_unary_pb2.ImageRequest(
        image_bytes=b"fake-image",
        prompt="Describe image"
    )
)

print("\nImageToText:")
print(response.text)


# ------------------------------------------------
# Text -> Audio
# ------------------------------------------------
response = stub.TextToAudio(
    multimodal_unary_pb2.TextRequest(
        text="Generate audio"
    )
)

print("\nTextToAudio:")
print(response.sampling_rate)


# ------------------------------------------------
# Audio -> Text
# ------------------------------------------------
audio_bytes = np.zeros(
    16000,
    dtype=np.float32
).tobytes()

response = stub.AudioToText(
    multimodal_unary_pb2.AudioRequest(
        audio_data=audio_bytes,
        sampling_rate=16000,
        prompt="Transcribe"
    )
)

print("\nAudioToText:")
print(response.text)


# ------------------------------------------------
# Text -> Video
# ------------------------------------------------
response = stub.TextToVideo(
    multimodal_unary_pb2.TextRequest(
        text="Generate video"
    )
)

print("\nTextToVideo:")
print(len(response.frames))


# ------------------------------------------------
# Video -> Text
# ------------------------------------------------
response = stub.VideoToText(
    multimodal_unary_pb2.VideoRequest(
        frames=[b"frame1", b"frame2"],
        prompt="Describe video"
    )
)

print("\nVideoToText:")
print(response.text)