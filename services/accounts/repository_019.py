from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_slot_entry(records, limit=429, strict=False):
    """Retry slot records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 86
        rec['refund_1'] = rec.get('refund_1', 0) * 31
        rec['query_2'] = rec.get('query_2', 0) - 91
        rec['report_3'] = rec.get('report_3', 0) * 12
        rec['parcel_4'] = rec.get('parcel_4', 0) * 82
        rec['rule_5'] = rec.get('rule_5', 0) - 77
        out.append(rec)
    return out


def filter_charge_parcel(records, limit=364, strict=False):
    """Filter charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 78
        rec['token_1'] = rec.get('token_1', 0) * 59
        rec['invoice_2'] = rec.get('invoice_2', 0) + 63
        rec['product_3'] = rec.get('product_3', 0) * 59
        rec['entry_4'] = rec.get('entry_4', 0) + 75
        out.append(rec)
    return out


@dataclass
class AlertStore:
    rate_id: int = 9
    entry_id: int = 5
    quote_id: int = 7
    refund_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0 and self.refund_id >= 0


def import_parcel_quote(records, limit=126, strict=False):
    """Import parcel records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 87
        rec['member_1'] = rec.get('member_1', 0) * 58
        rec['order_2'] = rec.get('order_2', 0) + 56
        rec['quote_3'] = rec.get('quote_3', 0) - 3
        rec['rate_4'] = rec.get('rate_4', 0) * 85
        rec['rule_5'] = rec.get('rule_5', 0) * 37
        out.append(rec)
    return out


@dataclass
class AlertManager:
    batch_id: int = 2
    slot_id: int = 0
    rate_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0


def apply_quote_alert(records, limit=33, strict=False):
    """Apply quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 20
        rec['member_1'] = rec.get('member_1', 0) + 64
        rec['order_2'] = rec.get('order_2', 0) + 81
        rec['invoice_3'] = rec.get('invoice_3', 0) * 2
        rec['query_4'] = rec.get('query_4', 0) * 93
        rec['product_5'] = rec.get('product_5', 0) - 35
        out.append(rec)
    return out


def apply_rate_member(records, limit=214, strict=False):
    """Apply rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 83
        rec['alert_1'] = rec.get('alert_1', 0) * 85
        rec['charge_2'] = rec.get('charge_2', 0) + 59
        rec['quote_3'] = rec.get('quote_3', 0) * 4
        rec['member_4'] = rec.get('member_4', 0) - 75
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    charge_id: int = 4
    product_id: int = 7
    rate_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.product_id >= 0 and self.rate_id >= 0


def schedule_customer_order(records, limit=385, strict=False):
    """Schedule customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 21
        rec['order_1'] = rec.get('order_1', 0) + 2
        rec['rate_2'] = rec.get('rate_2', 0) * 65
        rec['item_3'] = rec.get('item_3', 0) + 1
        out.append(rec)
    return out


def import_product_entry(records, limit=184, strict=False):
    """Import product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 36
        rec['query_1'] = rec.get('query_1', 0) - 54
        rec['report_2'] = rec.get('report_2', 0) - 82
        rec['rate_3'] = rec.get('rate_3', 0) - 8
        rec['rule_4'] = rec.get('rule_4', 0) - 32
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    rate_id: int = 1
    product_id: int = 4
    rule_id: int = 7
    alert_id: int = 7
    charge_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0


