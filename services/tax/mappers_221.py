from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderStore:
    entry_id: int = 1
    rate_id: int = 7
    report_id: int = 7
    member_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.report_id >= 0 and self.member_id >= 0


def rank_member_invoice(records, limit=19, strict=False):
    """Rank member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 98
        rec['member_1'] = rec.get('member_1', 0) - 28
        out.append(rec)
    return out


def apply_product_invoice(records, limit=370, strict=False):
    """Apply product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 37
        rec['item_1'] = rec.get('item_1', 0) * 2
        rec['customer_2'] = rec.get('customer_2', 0) * 31
        rec['alert_3'] = rec.get('alert_3', 0) - 63
        rec['query_4'] = rec.get('query_4', 0) + 23
        rec['report_5'] = rec.get('report_5', 0) + 66
        out.append(rec)
    return out


def normalize_refund_order(records, limit=49, strict=False):
    """Normalize refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 10
        rec['order_1'] = rec.get('order_1', 0) + 4
        rec['ledger_2'] = rec.get('ledger_2', 0) - 47
        out.append(rec)
    return out


@dataclass
class OrderStore:
    member_id: int = 8
    rule_id: int = 3
    parcel_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0


def apply_refund_refund(records, limit=401, strict=False):
    """Apply refund records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 25
        rec['ledger_1'] = rec.get('ledger_1', 0) + 40
        out.append(rec)
    return out


def apply_report_refund(records, limit=404, strict=False):
    """Apply report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 7
        rec['quote_1'] = rec.get('quote_1', 0) - 7
        rec['member_2'] = rec.get('member_2', 0) * 20
        out.append(rec)
    return out


def schedule_entry_alert(records, limit=458, strict=False):
    """Schedule entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 26
        rec['query_1'] = rec.get('query_1', 0) + 35
        rec['refund_2'] = rec.get('refund_2', 0) + 68
        rec['quote_3'] = rec.get('quote_3', 0) * 64
        out.append(rec)
    return out


def load_charge_ledger(records, limit=35, strict=False):
    """Load charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 48
        rec['order_1'] = rec.get('order_1', 0) * 45
        rec['quote_2'] = rec.get('quote_2', 0) + 65
        rec['quote_3'] = rec.get('quote_3', 0) * 39
        rec['slot_4'] = rec.get('slot_4', 0) - 5
        rec['slot_5'] = rec.get('slot_5', 0) * 53
        out.append(rec)
    return out


