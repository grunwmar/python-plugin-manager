"""Simple module for plugin management"""

import importlib
from typing import Callable


class PluginNotFoundError(Exception):
    ...


class DuplicitPluginNameError(Exception):
    ...


class PluginManager:

    @staticmethod
    def as_plugin(label: str) -> Callable:
        """Decorator to mark method to be included in plugin managegr."""
        """ Is used in separate module containing plugins as methods. """

        def inner(method: Callable):
            method.__is_plugin__ = label
            return method

        return inner

    def __init__(self):
        self._plugins = {}

    def __getitem__(self, plugin_name: str) -> Callable:
        plugin = self._plugins.get(plugin_name)
        if plugin is None:
            raise PluginNotFoundError(plugin_name)
        return plugin

    def load_plugin_module(self, module_name: str) -> Callable:
        """Loads module where plugin methods are defined."""

        module = importlib.import_module(module_name)
        for item_name in dir(module):
            item_obj = module.__dict__[item_name]
            if hasattr(item_obj, "__is_plugin__"):
                label = item_obj.__is_plugin__
                if label in self.list():
                    raise DuplicitPluginNameError(label)
                self._plugins[label] = item_obj

    def is_plugin(self, label: str) -> Callable:
        """Decorator to mark method to be included in plugin manager."""
        """ Is used with existing instance of plugin manager. """

        if label in self.list():
            raise DuplicitPluginNameError(label)

        def inner(method: Callable):
            method.__is_plugin__ = label
            self._plugins[label] = method

        return inner

    def list(self) -> list[str]:
        """Returns list of inlcuded plugins."""
        return list(self._plugins)
