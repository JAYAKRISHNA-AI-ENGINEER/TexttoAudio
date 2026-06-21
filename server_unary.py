import grpc
from concurrent import futures

import multimodal_unary_pb2
import multimodal_unary_pb2_grpc

from grpc_reflection.v1alpha import reflection


class GemmaUnaryServer(
    multimodal_unary_pb2_grpc.GemmaUnaryServiceServicer
):

    # -------------------------------------------------
    # Text -> Text
    # -------------------------------------------------
    def TextToText(self, request, context):

        print(f"[TextToText] Request: {request.text}")

        return multimodal_unary_pb2.TextResponse(
            text=f"Processed Text: {request.text}"
        )

    # -------------------------------------------------
    # Text -> Image
    # -------------------------------------------------
    def TextToImage(self, request, context):

        print(f"[TextToImage] Request: {request.text}")

        image_content = f"IMAGE_GENERATED_FOR::{request.text}"

        return multimodal_unary_pb2.ImageResponse(
            image_bytes=image_content.encode("utf-8")
        )

    # -------------------------------------------------
    # Image -> Text
    # -------------------------------------------------
    def ImageToText(self, request, context):

        image_size = len(request.image_bytes)

        print(
            f"[ImageToText] "
            f"Image Size={image_size} bytes, "
            f"Prompt={request.prompt}"
        )

        response_text = (
            f"Image received successfully. "
            f"Size={image_size} bytes. "
            f"Prompt='{request.prompt}'"
        )

        return multimodal_unary_pb2.TextResponse(
            text=response_text
        )

    # -------------------------------------------------
    # Text -> Audio
    # -------------------------------------------------
    def TextToAudio(self, request, context):

        print(f"[TextToAudio] Request: {request.text}")

        audio_content = (
            f"AUDIO_GENERATED_FOR::{request.text}"
        )

        return multimodal_unary_pb2.AudioResponse(
            audio_data=audio_content.encode("utf-8"),
            sampling_rate=16000
        )

    # -------------------------------------------------
    # Audio -> Text
    # -------------------------------------------------
    def AudioToText(self, request, context):

        audio_size = len(request.audio_data)

        print(
            f"[AudioToText] "
            f"Audio Size={audio_size} bytes, "
            f"Sampling Rate={request.sampling_rate}, "
            f"Prompt={request.prompt}"
        )

        response_text = (
            f"Audio received successfully. "
            f"Size={audio_size} bytes. "
            f"SamplingRate={request.sampling_rate}. "
            f"Prompt='{request.prompt}'"
        )

        return multimodal_unary_pb2.TextResponse(
            text=response_text
        )

    # -------------------------------------------------
    # Text -> Video
    # -------------------------------------------------
    def TextToVideo(self, request, context):

        print(f"[TextToVideo] Request: {request.text}")

        frame1 = f"FRAME1::{request.text}".encode()
        frame2 = f"FRAME2::{request.text}".encode()
        frame3 = f"FRAME3::{request.text}".encode()

        return multimodal_unary_pb2.VideoResponse(
            frames=[
                frame1,
                frame2,
                frame3
            ]
        )

    # -------------------------------------------------
    # Video -> Text
    # -------------------------------------------------
    def VideoToText(self, request, context):

        frame_count = len(request.frames)

        print(
            f"[VideoToText] "
            f"Frames={frame_count}, "
            f"Prompt={request.prompt}"
        )

        response_text = (
            f"Video received successfully. "
            f"Frames={frame_count}. "
            f"Prompt='{request.prompt}'"
        )

        return multimodal_unary_pb2.TextResponse(
            text=response_text
        )


def serve():

    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    multimodal_unary_pb2_grpc.add_GemmaUnaryServiceServicer_to_server(
        GemmaUnaryServer(),
        server
    )

    SERVICE_NAMES = (
        multimodal_unary_pb2.DESCRIPTOR.services_by_name[
            "GemmaUnaryService"
        ].full_name,
        reflection.SERVICE_NAME,
    )

    reflection.enable_server_reflection(
        SERVICE_NAMES,
        server
    )

    server.add_insecure_port("[::]:50051")

    server.start()

    print("=" * 60)
    print("gRPC Server Started")
    print("Port             : 50051")
    print("Reflection       : Enabled")
    print("Service          : GemmaUnaryService")
    print("=" * 60)

    server.wait_for_termination()


if __name__ == "__main__":
    serve()