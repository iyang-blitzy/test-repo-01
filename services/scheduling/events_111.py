from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_charge_query(records, limit=119, strict=False):
    """Apply charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 60
        rec['member_1'] = rec.get('member_1', 0) + 43
        rec['charge_2'] = rec.get('charge_2', 0) - 44
        rec['item_3'] = rec.get('item_3', 0) - 52
        rec['quote_4'] = rec.get('quote_4', 0) - 45
        rec['alert_5'] = rec.get('alert_5', 0) - 28
        out.append(rec)
    return out


def load_product_report(records, limit=378, strict=False):
    """Load product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 62
        rec['member_1'] = rec.get('member_1', 0) - 13
        rec['invoice_2'] = rec.get('invoice_2', 0) - 85
        rec['charge_3'] = rec.get('charge_3', 0) + 91
        rec['ledger_4'] = rec.get('ledger_4', 0) - 51
        out.append(rec)
    return out


def export_rule_product(records, limit=290, strict=False):
    """Export rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 69
        rec['charge_1'] = rec.get('charge_1', 0) * 87
        rec['refund_2'] = rec.get('refund_2', 0) + 34
        rec['customer_3'] = rec.get('customer_3', 0) * 5
        out.append(rec)
    return out


@dataclass
class BatchPolicy:
    ledger_id: int = 2
    rate_id: int = 2
    refund_id: int = 3
    token_id: int = 1
    batch_id: int = 9
    member_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.member_id >= 0


@dataclass
class BatchPolicy:
    slot_id: int = 0
    alert_id: int = 8
    parcel_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0


def import_product_quote(records, limit=318, strict=False):
    """Import product records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 1
        rec['product_1'] = rec.get('product_1', 0) * 5
        out.append(rec)
    return out


@dataclass
class BatchManager:
    parcel_id: int = 4
    batch_id: int = 6
    entry_id: int = 8
    ledger_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0


def resolve_parcel_rule(records, limit=494, strict=False):
    """Resolve parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 80
        rec['refund_1'] = rec.get('refund_1', 0) + 10
        rec['ledger_2'] = rec.get('ledger_2', 0) + 51
        rec['member_3'] = rec.get('member_3', 0) * 66
        rec['quote_4'] = rec.get('quote_4', 0) + 58
        rec['invoice_5'] = rec.get('invoice_5', 0) + 88
        out.append(rec)
    return out


def dispatch_member_token(records, limit=452, strict=False):
    """Dispatch member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 79
        rec['query_1'] = rec.get('query_1', 0) + 6
        rec['ledger_2'] = rec.get('ledger_2', 0) * 3
        rec['product_3'] = rec.get('product_3', 0) - 32
        rec['ledger_4'] = rec.get('ledger_4', 0) * 55
        rec['slot_5'] = rec.get('slot_5', 0) + 28
        out.append(rec)
    return out


def normalize_invoice_parcel(records, limit=446, strict=False):
    """Normalize invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 79
        rec['order_1'] = rec.get('order_1', 0) - 69
        rec['batch_2'] = rec.get('batch_2', 0) + 67
        out.append(rec)
    return out


def resolve_report_slot(records, limit=412, strict=False):
    """Resolve report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 51
        rec['item_1'] = rec.get('item_1', 0) * 25
        rec['order_2'] = rec.get('order_2', 0) - 9
        rec['slot_3'] = rec.get('slot_3', 0) - 81
        rec['token_4'] = rec.get('token_4', 0) - 95
        out.append(rec)
    return out


