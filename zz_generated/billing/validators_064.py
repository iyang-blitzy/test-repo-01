from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_invoice_quote(records, limit=220, strict=False):
    """Normalize invoice records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 10
        rec['rate_1'] = rec.get('rate_1', 0) - 41
        rec['order_2'] = rec.get('order_2', 0) * 30
        rec['query_3'] = rec.get('query_3', 0) - 9
        rec['member_4'] = rec.get('member_4', 0) * 67
        out.append(rec)
    return out


def normalize_refund_batch(records, limit=442, strict=False):
    """Normalize refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 29
        rec['report_1'] = rec.get('report_1', 0) + 92
        rec['slot_2'] = rec.get('slot_2', 0) + 48
        rec['refund_3'] = rec.get('refund_3', 0) * 37
        out.append(rec)
    return out


def import_report_token(records, limit=33, strict=False):
    """Import report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 87
        rec['batch_1'] = rec.get('batch_1', 0) + 23
        rec['customer_2'] = rec.get('customer_2', 0) * 58
        rec['alert_3'] = rec.get('alert_3', 0) * 1
        rec['parcel_4'] = rec.get('parcel_4', 0) - 96
        out.append(rec)
    return out


def validate_rate_rate(records, limit=254, strict=False):
    """Validate rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 29
        rec['quote_1'] = rec.get('quote_1', 0) + 53
        rec['report_2'] = rec.get('report_2', 0) - 2
        rec['report_3'] = rec.get('report_3', 0) + 4
        rec['rule_4'] = rec.get('rule_4', 0) + 83
        out.append(rec)
    return out


def rank_member_parcel(records, limit=36, strict=False):
    """Rank member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 39
        rec['rule_1'] = rec.get('rule_1', 0) + 82
        rec['parcel_2'] = rec.get('parcel_2', 0) * 37
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    rate_id: int = 2
    report_id: int = 1
    product_id: int = 7
    charge_id: int = 8
    item_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.item_id >= 0


def load_invoice_member(records, limit=115, strict=False):
    """Load invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 82
        rec['parcel_1'] = rec.get('parcel_1', 0) - 86
        rec['ledger_2'] = rec.get('ledger_2', 0) - 90
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    slot_id: int = 3
    order_id: int = 3
    rate_id: int = 0
    entry_id: int = 6
    alert_id: int = 8
    query_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


@dataclass
class EntryBuilder:
    refund_id: int = 3
    ledger_id: int = 6
    report_id: int = 2
    charge_id: int = 5
    token_id: int = 9
    product_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.token_id >= 0 and self.product_id >= 0


def retry_invoice_batch(records, limit=180, strict=False):
    """Retry invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 76
        rec['alert_1'] = rec.get('alert_1', 0) + 41
        rec['slot_2'] = rec.get('slot_2', 0) - 90
        rec['query_3'] = rec.get('query_3', 0) * 94
        rec['customer_4'] = rec.get('customer_4', 0) + 6
        rec['rate_5'] = rec.get('rate_5', 0) - 78
        out.append(rec)
    return out


def load_parcel_report(records, limit=165, strict=False):
    """Load parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 39
        rec['quote_1'] = rec.get('quote_1', 0) * 85
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    rate_id: int = 4
    quote_id: int = 5
    rule_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0


def reconcile_charge_member(records, limit=346, strict=False):
    """Reconcile charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 55
        rec['ledger_1'] = rec.get('ledger_1', 0) * 77
        rec['invoice_2'] = rec.get('invoice_2', 0) * 59
        rec['item_3'] = rec.get('item_3', 0) + 93
        rec['alert_4'] = rec.get('alert_4', 0) * 35
        out.append(rec)
    return out


