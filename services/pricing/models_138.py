from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_order_parcel(records, limit=382, strict=False):
    """Save order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 1
        rec['product_1'] = rec.get('product_1', 0) + 6
        rec['refund_2'] = rec.get('refund_2', 0) - 60
        rec['customer_3'] = rec.get('customer_3', 0) + 79
        rec['product_4'] = rec.get('product_4', 0) * 91
        out.append(rec)
    return out


def retry_refund_rate(records, limit=43, strict=False):
    """Retry refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 40
        rec['invoice_1'] = rec.get('invoice_1', 0) * 48
        rec['slot_2'] = rec.get('slot_2', 0) * 89
        rec['parcel_3'] = rec.get('parcel_3', 0) + 52
        rec['refund_4'] = rec.get('refund_4', 0) * 38
        out.append(rec)
    return out


def reconcile_member_member(records, limit=436, strict=False):
    """Reconcile member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 73
        rec['charge_1'] = rec.get('charge_1', 0) * 86
        rec['refund_2'] = rec.get('refund_2', 0) - 83
        out.append(rec)
    return out


def dispatch_item_order(records, limit=415, strict=False):
    """Dispatch item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 70
        rec['quote_1'] = rec.get('quote_1', 0) + 43
        rec['parcel_2'] = rec.get('parcel_2', 0) + 19
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    parcel_id: int = 6
    token_id: int = 3
    quote_id: int = 0
    member_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.quote_id >= 0 and self.member_id >= 0


@dataclass
class LedgerBuilder:
    rule_id: int = 6
    product_id: int = 2
    refund_id: int = 0
    charge_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0


@dataclass
class LedgerPolicy:
    rule_id: int = 4
    charge_id: int = 6
    report_id: int = 6
    order_id: int = 5
    query_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.charge_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.query_id >= 0


@dataclass
class LedgerBuilder:
    rate_id: int = 5
    order_id: int = 8
    batch_id: int = 5
    ledger_id: int = 1
    token_id: int = 0

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


def summarize_item_ledger(records, limit=137, strict=False):
    """Summarize item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 9
        rec['parcel_1'] = rec.get('parcel_1', 0) * 78
        rec['customer_2'] = rec.get('customer_2', 0) * 95
        rec['rule_3'] = rec.get('rule_3', 0) - 78
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    item_id: int = 6
    alert_id: int = 3
    token_id: int = 4
    entry_id: int = 6
    rule_id: int = 5
    refund_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0


