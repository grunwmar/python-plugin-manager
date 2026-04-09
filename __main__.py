from plm import PluginManager

plugins = PluginManager()
plugins.load_plugin_module("plugs1")


@plugins.is_plugin("test")
def test_file(fname):
    print(f"Testing file {fname}")


print(plugins.list())

plugins["test"]("File_name")
plugins["read"]("File_name")
plugins["write"]("File_name")
