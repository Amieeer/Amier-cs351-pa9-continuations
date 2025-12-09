from typing import Protocol, List, runtime_checkable


@runtime_checkable
class FileLike(Protocol):
    def write(self, text: str) -> None: ...
    def read(self) -> str: ...


class StringFile:
    def __init__(self):
        self.content = ""

    def write(self, text: str) -> None:
        self.content += text

    def read(self) -> str:
        return self.content


class ListFile:
    def __init__(self):
        self.lines: List[str] = []

    def write(self, text: str) -> None:
        self.lines.append(text)

    def read(self) -> str:
        return "".join(self.lines)


class CountingFile:
    def __init__(self, wrapped_file: FileLike):
        self.wrapped = wrapped_file
        self.writes = 0

    def write(self, text: str) -> None:
        self.writes += 1
        self.wrapped.write(text)

    def read(self) -> str:
        return self.wrapped.read()


def process_file(file_like: FileLike) -> str:
    file_like.write("Header\n")
    file_like.write("Content\n")
    file_like.write("Footer\n")
    return file_like.read()


if __name__ == "__main__":
    print("--- Testing StringFile ---")
    sf = StringFile()
    print(process_file(sf))

    print("\n--- Testing ListFile ---")
    lf = ListFile()
    print(process_file(lf))

    print("\n--- Testing CountingFile ---")
    cf = CountingFile(StringFile())
    process_file(cf)
    print(f"Write operations: {cf.writes}")
    print(cf.read())
