# Inference container — TorchServe
FROM pytorch/torchserve:0.9.0-cpu AS inference

USER root
RUN groupadd -r ztea && useradd -r -g ztea -u 1000 ztea

WORKDIR /home/model-server

COPY src/inference/handler.py /home/model-server/
COPY src/inference/config.properties /home/model-server/config.properties

USER ztea

EXPOSE 8080 8081 8082

ENTRYPOINT ["torchserve", "--start", "--foreground", \
            "--model-store", "/models", \
            "--ts-config", "/home/model-server/config.properties"]
