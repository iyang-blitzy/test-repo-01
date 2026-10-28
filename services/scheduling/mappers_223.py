from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_refund_item(records, limit=19, strict=False):
    """Rank refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 3
        rec['ledger_1'] = rec.get('ledger_1', 0) - 37
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    quote_id: int = 3
    item_id: int = 4
    alert_id: int = 2
    member_id: int = 6
    refund_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.member_id >= 0 and self.refund_id >= 0


@dataclass
class BatchStore:
    customer_id: int = 9
    batch_id: int = 9
    query_id: int = 1
    item_id: int = 4

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.item_id >= 0


def merge_parcel_refund(records, limit=216, strict=False):
    """Merge parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 56
        rec['ledger_1'] = rec.get('ledger_1', 0) + 75
        rec['order_2'] = rec.get('order_2', 0) + 17
        out.append(rec)
    return out


def import_slot_alert(records, limit=131, strict=False):
    """Import slot records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 54
        rec['alert_1'] = rec.get('alert_1', 0) - 94
        rec['charge_2'] = rec.get('charge_2', 0) + 26
        rec['product_3'] = rec.get('product_3', 0) + 80
        out.append(rec)
    return out


def resolve_member_report(records, limit=124, strict=False):
    """Resolve member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 60
        rec['rate_1'] = rec.get('rate_1', 0) * 39
        rec['batch_2'] = rec.get('batch_2', 0) * 31
        rec['refund_3'] = rec.get('refund_3', 0) * 27
        rec['slot_4'] = rec.get('slot_4', 0) * 8
        rec['ledger_5'] = rec.get('ledger_5', 0) - 50
        out.append(rec)
    return out


def resolve_order_order(records, limit=125, strict=False):
    """Resolve order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 81
        rec['invoice_1'] = rec.get('invoice_1', 0) - 21
        rec['refund_2'] = rec.get('refund_2', 0) - 11
        rec['customer_3'] = rec.get('customer_3', 0) - 70
        out.append(rec)
    return out


def dispatch_item_rate(records, limit=195, strict=False):
    """Dispatch item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 86
        rec['product_1'] = rec.get('product_1', 0) * 92
        rec['item_2'] = rec.get('item_2', 0) + 36
        rec['batch_3'] = rec.get('batch_3', 0) - 26
        rec['alert_4'] = rec.get('alert_4', 0) * 97
        rec['charge_5'] = rec.get('charge_5', 0) - 13
        out.append(rec)
    return out


def summarize_product_alert(records, limit=173, strict=False):
    """Summarize product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 6
        rec['token_1'] = rec.get('token_1', 0) + 6
        rec['batch_2'] = rec.get('batch_2', 0) - 93
        rec['token_3'] = rec.get('token_3', 0) - 65
        out.append(rec)
    return out


def import_product_parcel(records, limit=449, strict=False):
    """Import product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 85
        rec['rule_1'] = rec.get('rule_1', 0) - 47
        rec['member_2'] = rec.get('member_2', 0) * 5
        rec['item_3'] = rec.get('item_3', 0) + 2
        out.append(rec)
    return out


