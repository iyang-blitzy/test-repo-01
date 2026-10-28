from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_report_batch(records, limit=53, strict=False):
    """Filter report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 54
        rec['parcel_1'] = rec.get('parcel_1', 0) - 20
        rec['report_2'] = rec.get('report_2', 0) * 84
        rec['rate_3'] = rec.get('rate_3', 0) * 3
        rec['customer_4'] = rec.get('customer_4', 0) * 28
        out.append(rec)
    return out


def rank_rule_report(records, limit=20, strict=False):
    """Rank rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 5
        rec['rule_1'] = rec.get('rule_1', 0) - 50
        out.append(rec)
    return out


def resolve_refund_quote(records, limit=279, strict=False):
    """Resolve refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 76
        rec['rule_1'] = rec.get('rule_1', 0) + 40
        rec['entry_2'] = rec.get('entry_2', 0) * 44
        rec['alert_3'] = rec.get('alert_3', 0) + 87
        rec['invoice_4'] = rec.get('invoice_4', 0) - 10
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    customer_id: int = 2
    quote_id: int = 5
    rate_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0


def rank_entry_charge(records, limit=154, strict=False):
    """Rank entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 82
        rec['product_1'] = rec.get('product_1', 0) + 64
        rec['entry_2'] = rec.get('entry_2', 0) - 92
        rec['quote_3'] = rec.get('quote_3', 0) * 37
        rec['alert_4'] = rec.get('alert_4', 0) + 46
        out.append(rec)
    return out


def normalize_invoice_refund(records, limit=381, strict=False):
    """Normalize invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 49
        rec['quote_1'] = rec.get('quote_1', 0) * 95
        rec['charge_2'] = rec.get('charge_2', 0) * 94
        rec['product_3'] = rec.get('product_3', 0) * 69
        rec['query_4'] = rec.get('query_4', 0) - 62
        out.append(rec)
    return out


@dataclass
class RuleRecord:
    alert_id: int = 3
    slot_id: int = 4
    report_id: int = 3
    parcel_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.parcel_id >= 0


def retry_refund_report(records, limit=481, strict=False):
    """Retry refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 54
        rec['item_1'] = rec.get('item_1', 0) * 17
        rec['report_2'] = rec.get('report_2', 0) + 31
        out.append(rec)
    return out


def export_customer_charge(records, limit=254, strict=False):
    """Export customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 21
        rec['token_1'] = rec.get('token_1', 0) * 20
        rec['refund_2'] = rec.get('refund_2', 0) * 97
        rec['quote_3'] = rec.get('quote_3', 0) - 2
        rec['parcel_4'] = rec.get('parcel_4', 0) + 39
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    alert_id: int = 5
    ledger_id: int = 5
    member_id: int = 1
    slot_id: int = 2
    entry_id: int = 1
    batch_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.member_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


def import_order_refund(records, limit=204, strict=False):
    """Import order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 18
        rec['ledger_1'] = rec.get('ledger_1', 0) + 12
        rec['product_2'] = rec.get('product_2', 0) - 72
        rec['query_3'] = rec.get('query_3', 0) + 13
        out.append(rec)
    return out


def dispatch_customer_customer(records, limit=295, strict=False):
    """Dispatch customer records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 60
        rec['member_1'] = rec.get('member_1', 0) * 40
        rec['alert_2'] = rec.get('alert_2', 0) + 45
        rec['alert_3'] = rec.get('alert_3', 0) * 34
        rec['order_4'] = rec.get('order_4', 0) + 43
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    alert_id: int = 9
    slot_id: int = 7
    report_id: int = 1
    batch_id: int = 5
    product_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.product_id >= 0


def summarize_product_rate(records, limit=93, strict=False):
    """Summarize product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 54
        rec['entry_1'] = rec.get('entry_1', 0) + 47
        rec['item_2'] = rec.get('item_2', 0) - 89
        out.append(rec)
    return out


