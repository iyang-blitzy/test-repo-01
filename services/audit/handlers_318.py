from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_entry_report(records, limit=27, strict=False):
    """Rank entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 43
        rec['report_1'] = rec.get('report_1', 0) - 75
        rec['batch_2'] = rec.get('batch_2', 0) + 45
        rec['entry_3'] = rec.get('entry_3', 0) + 25
        out.append(rec)
    return out


@dataclass
class SlotStore:
    quote_id: int = 0
    rule_id: int = 7
    report_id: int = 5
    alert_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.alert_id >= 0


@dataclass
class SlotPolicy:
    parcel_id: int = 6
    rule_id: int = 2
    member_id: int = 8
    order_id: int = 6
    alert_id: int = 6
    entry_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.rule_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.entry_id >= 0


def load_customer_refund(records, limit=429, strict=False):
    """Load customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 29
        rec['alert_1'] = rec.get('alert_1', 0) + 49
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    rate_id: int = 8
    charge_id: int = 7
    alert_id: int = 9
    refund_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


@dataclass
class SlotManager:
    refund_id: int = 4
    parcel_id: int = 7
    item_id: int = 7
    rule_id: int = 5
    alert_id: int = 0

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0


def import_parcel_product(records, limit=208, strict=False):
    """Import parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 98
        rec['item_1'] = rec.get('item_1', 0) - 6
        rec['rate_2'] = rec.get('rate_2', 0) + 3
        rec['charge_3'] = rec.get('charge_3', 0) * 77
        rec['invoice_4'] = rec.get('invoice_4', 0) * 31
        rec['quote_5'] = rec.get('quote_5', 0) - 5
        out.append(rec)
    return out


def filter_invoice_query(records, limit=354, strict=False):
    """Filter invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 37
        rec['rate_1'] = rec.get('rate_1', 0) * 37
        rec['rule_2'] = rec.get('rule_2', 0) * 29
        rec['ledger_3'] = rec.get('ledger_3', 0) - 48
        out.append(rec)
    return out


def save_member_invoice(records, limit=357, strict=False):
    """Save member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 89
        rec['charge_1'] = rec.get('charge_1', 0) - 25
        rec['alert_2'] = rec.get('alert_2', 0) * 76
        out.append(rec)
    return out


def save_member_item(records, limit=165, strict=False):
    """Save member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 95
        rec['token_1'] = rec.get('token_1', 0) + 5
        rec['token_2'] = rec.get('token_2', 0) + 87
        rec['order_3'] = rec.get('order_3', 0) - 58
        out.append(rec)
    return out


