from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_sources import upstream_request


class UpstreamRequestTest(unittest.TestCase):
    @patch.dict('os.environ', GITHUB_TOKEN='example')
    def test_token_is_only_sent_to_the_github_api_without_forwarding(self):
        request = upstream_request('https://api.github.com/repos/a2aproject/A2A/commits/main')
        self.assertEqual(request.get_header('Authorization'), 'Bearer example')
        self.assertNotIn('Authorization', request.headers)
        for url in ['https://registry.npmjs.org/@a2a-js/sdk/latest', 'http://api.github.com']:
            self.assertFalse(upstream_request(url).has_header('Authorization'))
