import hashlib
import io
import json
import unittest
import zipfile

from validate_registry import Invalid, check_archive, validate


def dependency():
    return dict(id="community.study", github_spec="iris-plugins/iris-plugin-study",
                min_version="0.1.0", feature="记到笔记", contract=dict(id="notes.append", version=1))


def entry():
    return dict(id="community.minutes", github_spec="iris-plugins/iris-plugin-minutes",
                kind="tool", name="影音纪要", summary="整理纪要", api_version="0.1.8",
                dependencies=[dependency()], permissions_hint=["ui_dock_panel"])


def directory(row, schema=2):
    return json.dumps(dict(entries=[row], schema_version=schema)).encode()


class RegistryTests(unittest.TestCase):
    def test_optional_dependencies(self):
        self.assertEqual(len(validate(directory(entry()))), 1)
        builtin = dict(id="iris.guides", min_version="0.1.0", feature="参考线")
        self.assertTrue(validate(directory(dict(entry(), dependencies=[builtin]))))
        for delta in (dict(id="COMMUNITY.Minutes"), dict(github_spec="bad--user/repo"),
                      dict(github_spec="user/repo#tag"), dict(feature="a"*121), dict(feature_en=None),
                      dict(min_version="01.2.3"), dict(contract=dict(id="notes.append", version=True)),
                      dict(contract=dict(id="notes.append", version=65536)), dict(unknown=1)):
            with self.subTest(delta=delta), self.assertRaises(Invalid):
                validate(directory(dict(entry(), dependencies=[dict(dependency(), **delta)])))

    def test_limits_and_version(self):
        for doc in [directory(entry(), 1), directory(entry(), 2.0),
                    directory(dict(entry(), api_version="0.1.6")),
                    directory(dict(entry(), dependencies=[dependency(), dict(dependency(), id="COMMUNITY.study")])),
                    directory(dict(entry(), dependencies=[dict(dependency(), id=f"tool{i}") for i in range(9)]))]:
            with self.assertRaises(Invalid):
                validate(doc)

    def test_release_must_match_in_both_directions(self):
        name = "community.minutes-v0.1.1.irisplugin"
        for deps in ([], [dependency()]):
            data = io.BytesIO()
            with zipfile.ZipFile(data, "w") as archive:
                archive.writestr("plugin.json", json.dumps(dict(entry(), version="0.1.1", dependencies=deps)))
            raw = data.getvalue()
            sums = f"{hashlib.sha256(raw).hexdigest()}  {name}\n"
            check_archive(dict(entry(), dependencies=deps), raw, name, sums)
            with self.assertRaisesRegex(Invalid, "dependencies"):
                check_archive(dict(entry(), dependencies=[] if deps else [dependency()]), raw, name, sums)
            with self.assertRaisesRegex(Invalid, "SHA256SUMS"):
                check_archive(entry(), raw, name, sums * 2)
