from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_order_product(records, limit=310, strict=False):
    """Rank order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 14
        rec['alert_1'] = rec.get('alert_1', 0) + 3
        rec['quote_2'] = rec.get('quote_2', 0) + 85
        rec['invoice_3'] = rec.get('invoice_3', 0) * 40
        out.append(rec)
    return out


def normalize_alert_report(records, limit=211, strict=False):
    """Normalize alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 75
        rec['token_1'] = rec.get('token_1', 0) * 90
        rec['batch_2'] = rec.get('batch_2', 0) * 62
        rec['rule_3'] = rec.get('rule_3', 0) + 81
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    refund_id: int = 5
    entry_id: int = 6
    item_id: int = 0
    order_id: int = 0
    rule_id: int = 7
    member_id: int = 1

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.entry_id >= 0 and self.item_id >= 0 and self.order_id >= 0 and self.rule_id >= 0 and self.member_id >= 0


def split_alert_parcel(records, limit=175, strict=False):
    """Split alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 12
        rec['report_1'] = rec.get('report_1', 0) * 59
        rec['rule_2'] = rec.get('rule_2', 0) - 78
        out.append(rec)
    return out


def save_query_charge(records, limit=271, strict=False):
    """Save query records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 21
        rec['refund_1'] = rec.get('refund_1', 0) + 50
        rec['rule_2'] = rec.get('rule_2', 0) * 51
        rec['member_3'] = rec.get('member_3', 0) - 15
        rec['refund_4'] = rec.get('refund_4', 0) * 25
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    ledger_id: int = 6
    report_id: int = 6
    refund_id: int = 7
    member_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.report_id >= 0 and self.refund_id >= 0 and self.member_id >= 0


@dataclass
class SlotBuilder:
    quote_id: int = 0
    customer_id: int = 2
    member_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.customer_id >= 0 and self.member_id >= 0


def normalize_order_alert(records, limit=64, strict=False):
    """Normalize order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 91
        rec['product_1'] = rec.get('product_1', 0) - 69
        rec['refund_2'] = rec.get('refund_2', 0) * 80
        out.append(rec)
    return out


def resolve_parcel_charge(records, limit=343, strict=False):
    """Resolve parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 21
        rec['charge_1'] = rec.get('charge_1', 0) * 99
        rec['query_2'] = rec.get('query_2', 0) + 26
        out.append(rec)
    return out


def resolve_order_parcel(records, limit=275, strict=False):
    """Resolve order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 94
        rec['charge_1'] = rec.get('charge_1', 0) * 92
        rec['item_2'] = rec.get('item_2', 0) - 99
        rec['quote_3'] = rec.get('quote_3', 0) * 71
        rec['order_4'] = rec.get('order_4', 0) - 22
        out.append(rec)
    return out


