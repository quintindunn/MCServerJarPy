from importlib.metadata import metadata
from urllib.request import urlopen

import json
import platform
import urllib.request
import urllib.parse
import urllib.error

from typing import Iterator

project = metadata("MCServerJar")

class Response:
    def __init__(self, response):
        self._response = response
        self.status_code = response.code
        self.headers = response.headers
        self.url = response.url
        self.reason = response.reason

        self._content: bytes | None = None

    @property
    def content(self) -> bytes:
        """
        :return: Returns all the bytes from the response of a request.
        """

        if self._content is None:
            self._content = self._response.read()
        return self._content

    @property
    def text(self) -> str:
        """
        :return: Returns all the decoded text from a request.
        """

        encoding = self.headers.get_content_charset() or "utf-8"
        return self.content.decode(encoding, errors="replace")

    def json(self):
        """
        :return: Returns the content of a request loaded as JSON.
        """

        return json.loads(self.content)

    def iter_content(self, chunk_size: int = 1024*1024) -> Iterator[bytes]:
        """
        Iterates through the request's response, returning smaller chunks of it instead of all of the content at once.
        :param chunk_size: The size of the chunks.
        :return: Iterator yielding each bite of the response.
        """

        if self._content is not None:
            for i in range(0, len(self._content), chunk_size):
                yield self._content[i:i + chunk_size]
            return

        while chunk := self._response.read(chunk_size):
            yield chunk

    def raise_for_status(self) -> None:
        """
        Raises an HTTPError Exception if the status code is an error.
        """

        if 400 <= self.status_code < 600:
            raise urllib.error.HTTPError(
                self.url,
                self.status_code,
                self.reason,
                self.headers,
                self._response,
            )

    def close(self) -> None:
        """
        Closes a response.
        """

        self._response.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


class Requester:
    BASE_HEADERS = {
        "User-Agent": (
            f"{project['name']}/{project['version']} "
            f"Python/{platform.python_version()} "
            "(+https://github.com/quintindunn/MCServerJarPy)"
        ),
        "Accept": "*/*",
        "Accept-Encoding": "identity",
    }

    @staticmethod
    def get(
        url: str,
        params: dict | None = None,
        headers: dict | None = None,
        timeout: float = 30,
        stream: bool = False,
    ) -> Response:
        """
        Creates a GET request to a URL.
        :param url: The url to make the request to
        :param params: The query parameters of the request in {key: value}.
        :param headers: The headers of the request to get added to Requester.BASE_HEADERS
        :param timeout: How long until the request should time out.
        :param stream: Whether the request should be streamed.
        :return: Populated Response object.
        """

        new_headers = Requester.BASE_HEADERS.copy()
        new_headers.update(headers or {})

        if params:
            parts = urllib.parse.urlsplit(url)
            query = urllib.parse.urlencode(params, doseq=True)

            if parts.query:
                query = f"{parts.query}&{query}"

            url = urllib.parse.urlunsplit(
                parts._replace(query=query)
            )

        request = urllib.request.Request(
            url=url,
            headers=new_headers,
            method="GET",
        )

        try:
            response = Response(
                urllib.request.urlopen(request, timeout=timeout)
            )
        except urllib.error.HTTPError as e:
            response = Response(e)

        if not stream:
            try:
                _ = response.content
            finally:
                response.close()

        return response
