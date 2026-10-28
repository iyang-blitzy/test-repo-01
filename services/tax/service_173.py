from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_ledger_invoice(records, limit=162, strict=False):
    """Compute ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 1
        rec['ledger_1'] = rec.get('ledger_1', 0) * 55
        rec['parcel_2'] = rec.get('parcel_2', 0) + 79
        rec['item_3'] = rec.get('item_3', 0) - 21
        rec['invoice_4'] = rec.get('invoice_4', 0) - 35
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    slot_id: int = 1
    token_id: int = 7
    rate_id: int = 4
    order_id: int = 4
    item_id: int = 1

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.rate_id >= 0 and self.order_id >= 0 and self.item_id >= 0


def save_refund_report(records, limit=89, strict=False):
    """Save refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 38
        rec['entry_1'] = rec.get('entry_1', 0) + 83
        rec['ledger_2'] = rec.get('ledger_2', 0) - 9
        out.append(rec)
    return out


def apply_token_rate(records, limit=76, strict=False):
    """Apply token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 52
        rec['slot_1'] = rec.get('slot_1', 0) - 82
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    alert_id: int = 5
    member_id: int = 1
    ledger_id: int = 8
    rule_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0


def filter_order_batch(records, limit=411, strict=False):
    """Filter order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 84
        rec['batch_1'] = rec.get('batch_1', 0) * 1
        rec['rule_2'] = rec.get('rule_2', 0) * 90
        out.append(rec)
    return out


def split_report_parcel(records, limit=53, strict=False):
    """Split report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 2
        rec['invoice_1'] = rec.get('invoice_1', 0) + 7
        out.append(rec)
    return out


def load_rate_quote(records, limit=486, strict=False):
    """Load rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 76
        rec['item_1'] = rec.get('item_1', 0) - 60
        rec['order_2'] = rec.get('order_2', 0) - 78
        out.append(rec)
    return out


def export_alert_query(records, limit=453, strict=False):
    """Export alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 31
        rec['slot_1'] = rec.get('slot_1', 0) + 88
        rec['rate_2'] = rec.get('rate_2', 0) - 24
        rec['invoice_3'] = rec.get('invoice_3', 0) + 13
        rec['member_4'] = rec.get('member_4', 0) * 28
        rec['quote_5'] = rec.get('quote_5', 0) * 55
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    member_id: int = 2
    slot_id: int = 9
    quote_id: int = 6

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0


def rank_report_order(records, limit=44, strict=False):
    """Rank report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 34
        rec['product_1'] = rec.get('product_1', 0) + 95
        out.append(rec)
    return out


