from __future__ import annotations

import base64
import json
import re
import unittest
from unittest.mock import Mock, patch

from sopel_github import plugin

class TestGithub(unittest.TestCase):
    def test_file_preview(self):
        data = json.dumps({
            'type': 'file',
            'path': 'docs/guide.rst',
            'content': base64.b64encode(b'first\nsecond\nthird').decode(),
        })
        for suffix in ('#L2', '?plain=1#L2', '?plain=1&view=code#L2-L3', '?plain=1'):
            with self.subTest(suffix=suffix):
                bot = Mock()
                url = 'https://github.com/org/repo/blob/main/docs/guide.rst' + suffix
                match = re.fullmatch(plugin.contentURL, url)
                self.assertIsNotNone(match)
                with patch.object(plugin, 'fetch_api_endpoint', return_value=data) as fetch:
                    plugin.file_info(bot, None, match)
                fetch.assert_called_once_with(
                    bot, 'https://api.github.com/repos/org/repo/contents/docs/guide.rst?ref=main'
                )
                message = bot.say.call_args[0][0]
                self.assertEqual('second' in message, '#L2' in suffix)
                self.assertEqual('to L3' in message, '-L3' in suffix)
