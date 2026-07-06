import time

from google.genai.errors import ServerError, ClientError


def generate_with_retry(
    client,
    model,
    contents,
    config=None,
    max_retries=4,
):
    """
    Calls Gemini with automatic retry for temporary server errors.

    Retries on:
    - 503 UNAVAILABLE
    - 429 RESOURCE_EXHAUSTED

    Exponential Backoff:
        2s
        4s
        8s
        16s
    """

    delay = 2

    for attempt in range(max_retries):

        try:

            if config is None:

                return client.models.generate_content(
                    model=model,
                    contents=contents
                )

            return client.models.generate_content(
                model=model,
                contents=contents,
                config=config
            )

        except ServerError as e:

            print(f"\n503 Server Busy. Retrying in {delay} seconds...")

            time.sleep(delay)

            delay *= 2

        except ClientError as e:

            if "429" in str(e):

                print(f"\n429 Rate Limit. Retrying in {delay} seconds...")

                time.sleep(delay)

                delay *= 2

            else:
                raise

    print("\nGemini unavailable. Switching to Demo Mode.")

    return None