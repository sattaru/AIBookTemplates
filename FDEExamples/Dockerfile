# Author: Praveen Sattaru
FROM python:3.12-slim
WORKDIR /work/FDEExamples
COPY *.py costs.json ./
USER 10001:10001
RUN python -B test_labs.py
ENTRYPOINT ["python", "-B", "lab.py"]
CMD ["list"]
