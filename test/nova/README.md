# Tests for the Nova version

`tonova.py` turns `test/FeedTest.java` into the tests for Feed for Nova. It puts Nova in Nocebo's place, leaves out the 12 tests about updates and the list of options, and adds the 6 in `nova_tests.txt`.

    python3 test/nova/tonova.py test/FeedTest.java out/FeedTest.java

Then compile and run the result against a build made with `LAUNCHER=nova`. The page checks in `test/*.js` are the same for both apps.
