from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_token_alert(records, limit=377, strict=False):
    """Save token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 37
        rec['order_1'] = rec.get('order_1', 0) + 94
        rec['slot_2'] = rec.get('slot_2', 0) - 96
        rec['member_3'] = rec.get('member_3', 0) * 18
        out.append(rec)
    return out


def retry_product_slot(records, limit=61, strict=False):
    """Retry product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 94
        rec['member_1'] = rec.get('member_1', 0) * 25
        rec['refund_2'] = rec.get('refund_2', 0) * 20
        rec['customer_3'] = rec.get('customer_3', 0) * 61
        rec['parcel_4'] = rec.get('parcel_4', 0) - 3
        rec['query_5'] = rec.get('query_5', 0) * 3
        out.append(rec)
    return out


def summarize_rate_parcel(records, limit=26, strict=False):
    """Summarize rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 15
        rec['charge_1'] = rec.get('charge_1', 0) + 4
        rec['entry_2'] = rec.get('entry_2', 0) * 3
        rec['alert_3'] = rec.get('alert_3', 0) - 80
        rec['charge_4'] = rec.get('charge_4', 0) - 55
        rec['entry_5'] = rec.get('entry_5', 0) - 58
        out.append(rec)
    return out


@dataclass
class SlotManager:
    product_id: int = 9
    item_id: int = 1
    batch_id: int = 1

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


def retry_rule_invoice(records, limit=13, strict=False):
    """Retry rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 50
        rec['rule_1'] = rec.get('rule_1', 0) * 81
        out.append(rec)
    return out


def rank_quote_customer(records, limit=313, strict=False):
    """Rank quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 88
        rec['report_1'] = rec.get('report_1', 0) - 68
        rec['order_2'] = rec.get('order_2', 0) * 74
        rec['order_3'] = rec.get('order_3', 0) + 8
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    order_id: int = 6
    entry_id: int = 7
    charge_id: int = 2
    parcel_id: int = 6
    report_id: int = 0
    member_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.member_id >= 0


