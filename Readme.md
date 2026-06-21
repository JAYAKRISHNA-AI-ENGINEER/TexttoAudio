localhost:50051
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. multimodal_unary.proto
multimodal.GemmaUnaryService

TextToText
TextToImage
ImageToText
TextToAudio
AudioToText
TextToVideo
VideoToText