"""
Tests for L{txzmq}.
"""
from twisted.internet import defer, reactor


def _wait(interval):
    d = defer.Deferred()
    reactor.callLater(interval, d.callback, None)

    return d


def _waitFor(predicate, timeout=1.0, interval=0.005):
    d = defer.Deferred()
    d.addTimeout(timeout, reactor)

    def poll():
        if d.called:
            return
        try:
            ready = predicate()
        except Exception as e:
            d.errback(e)
            return

        if ready:
            d.callback(None)
        else:
            reactor.callLater(interval, poll)

    reactor.callLater(0, poll)
    return d
