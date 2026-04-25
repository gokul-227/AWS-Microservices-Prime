FROM public.ecr.aws/lambda/python:3.11

# Copy requirements.txt from the app directory
COPY app/requirements.txt ${LAMBDA_TASK_ROOT}

# Install dependencies
RUN pip install -r requirements.txt

# Copy all application files from the app directory
COPY app/main.py app/prime.py app/db.py app/models.py app/lambda_handler.py ${LAMBDA_TASK_ROOT}

# Set the CMD to your handler
CMD [ "lambda_handler.handler" ]
